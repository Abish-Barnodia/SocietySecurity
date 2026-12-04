import { Request, Response, NextFunction } from 'express';
import { prisma } from '../../config/prisma';
import { sendSuccess } from '../../utils/response.util';
import { AppError } from '../../middlewares/error.middleware';

export const getAllBroadcasts = async (req: Request, res: Response, next: NextFunction) => {
  try {
    // ponytail: strictly scope broadcasts to caller's propertyId
    const propertyId = req.user?.propertyId;
    if (!propertyId && req.user?.role !== 'SUPER_ADMIN') {
      return next(new AppError('Property context not found', 404));
    }

    const broadcasts = await prisma.broadcast.findMany({
      where: propertyId ? { propertyId } : {},
      orderBy: { sentAt: 'desc' },
    });
    return sendSuccess(res, 200, 'All broadcasts fetched', broadcasts);
  } catch (err) { next(err); }
};

export const createBroadcast = async (req: Request, res: Response, next: NextFunction) => {
  try {
    const { title, body, targetScope } = req.body;
    // ponytail: require caller's propertyId instead of falling back to first property
    const propertyId = req.user?.propertyId;
    if (!propertyId) {
      return next(new AppError('Property context not found', 404));
    }

    const broadcast = await prisma.broadcast.create({
      data: {
        title,
        body,
        targetScope,
        propertyId,
        sentBy: req.user?.userId || 'System',
      },
    });

    return sendSuccess(res, 201, 'Broadcast created successfully', broadcast);
  } catch (err) { next(err); }
};
