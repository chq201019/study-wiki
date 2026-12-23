---
title: "中断服务程序（ISR）设计"
description: "中断服务程序（ISR）设计：共 46 篇文档"
sidebar_label: "目录"
---

# 中断服务程序（ISR）设计

> 本目录共 **46 篇**。

[← 上一目录：Rust GPIO / 中断 / 定时器与 embedded-hal / Embassy 入门](../r07-sw-02-deepen/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：rust →](../rust/index.mdx)

## 目录

1. [LittleFS 元数据与掉电原子性：LittleFS 挂载/目录/原子写](./r07-deepen-sw-03-001.md)
2. [SD 卡 SPI 驱动初始化：Flash 驱动：JEDEC ID/擦写/校验（掉电）](./r07-deepen-sw-03-002.md)
3. [Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（回滚）](./r07-deepen-sw-03-003.md)
4. [LittleFS 元数据与掉电原子性：LittleFS 挂载/目录/原子写（校验）](./r07-deepen-sw-03-004.md)
5. [Flash 全片擦除与块擦除：Flash 驱动：JEDEC ID/擦写/校验（验收）](./r07-deepen-sw-03-005.md)
6. [SPI Flash 扇区擦除与页编程：CRC/ECC/校验和与数据恢复（排错）](./r07-deepen-sw-03-006.md)
7. [SPIFFS 与 LittleFS 对比：LittleFS 挂载/目录/原子写（长稳）](./r07-deepen-sw-03-007.md)
8. [FATFS 挂载与 f_mount：掉电/压力/寿命测试与 CI mock](./r07-deepen-sw-03-008.md)
9. [LittleFS 配置与移植：POSIX/stdio 文件 API 与错误处理（对照）](./r07-deepen-sw-03-009.md)
10. [磨损均衡动态与静态：CRC/ECC/校验和与数据恢复（坏块）](./r07-deepen-sw-03-010.md)
11. [SPIFFS 与 LittleFS 对比：POSIX/stdio 文件 API 与错误处理（量产）](./r07-deepen-sw-03-011.md)
12. [SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（冷启动）](./r07-deepen-sw-03-012.md)
13. [Flash 磨损与写放大测量：磨损均衡与坏块管理（高速）](./r07-deepen-sw-03-013.md)
14. [QSPI Flash 驱动四线读写：Flash 驱动：JEDEC ID/擦写/校验（对照）](./r07-deepen-sw-03-014.md)
15. [SPI NAND 坏块表与 ECC：Flash 驱动：JEDEC ID/擦写/校验（高速）](./r07-deepen-sw-03-015.md)
16. [FATFS 挂载与 f_mount：LittleFS 挂载/目录/原子写（低功耗）](./r07-deepen-sw-03-016.md)
17. [Flash 全片擦除与块擦除：镜像制作与烧录/日志读取（压测）](./r07-deepen-sw-03-017.md)
18. [Flash 全片擦除与块擦除：镜像制作与烧录/日志读取（冷启动）](./r07-deepen-sw-03-018.md)
19. [FATFS 挂载与 f_mount：掉电/压力/寿命测试与 CI mock（压测）](./r07-deepen-sw-03-019.md)
20. [SPIFFS 与 LittleFS 对比：掉电一致性与 fsync/rename 策略（排错）](./r07-deepen-sw-03-020.md)
21. [磨损均衡动态与静态：Flash 驱动：JEDEC ID/擦写/校验（量产）](./r07-deepen-sw-03-021.md)
22. [QSPI Flash 驱动四线读写：镜像制作与烧录/日志读取（压测）](./r07-deepen-sw-03-022.md)
23. [Flash 全片擦除与块擦除：Flash 驱动：JEDEC ID/擦写/校验（低功耗）](./r07-deepen-sw-03-023.md)
24. [SPIFFS 与 LittleFS 对比：掉电一致性与 fsync/rename 策略（冷启动）](./r07-deepen-sw-03-024.md)
25. [磨损均衡动态与静态：CRC/ECC/校验和与数据恢复（校验）](./r07-deepen-sw-03-025.md)
26. [LittleFS 配置与移植：POSIX/stdio 文件 API 与错误处理（满盘）](./r07-deepen-sw-03-026.md)
27. [FATFS 挂载与 f_mount：POSIX/stdio 文件 API 与错误处理（验收）](./r07-deepen-sw-03-027.md)
28. [Flash 磨损与写放大测量：镜像制作与烧录/日志读取](./r07-deepen-sw-03-028.md)
29. [磨损均衡动态与静态：分区表与 NVS/配置存储（冷启动）](./r07-deepen-sw-03-029.md)
30. [磨损均衡动态与静态：CRC/ECC/校验和与数据恢复](./r07-deepen-sw-03-030.md)
31. [Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（校验）](./r07-deepen-sw-03-031.md)
32. [SPIFFS 与 LittleFS 对比：FATFS/SPIFFS 配置与兼容（验收）](./r07-deepen-sw-03-032.md)
33. [Flash 磨损与写放大测量：磨损均衡与坏块管理（验收）](./r07-deepen-sw-03-033.md)
34. [SPI Flash 扇区擦除与页编程：镜像制作与烧录/日志读取（高速）](./r07-deepen-sw-03-034.md)
35. [磨损均衡动态与静态：写入放大与空间回收/GC（加密）](./r07-deepen-sw-03-035.md)
36. [SPI NAND 坏块表与 ECC：磨损均衡与坏块管理（压测）](./r07-deepen-sw-03-036.md)
37. [Flash 地址映射与分区表：分区表与 NVS/配置存储（压测）](./r07-deepen-sw-03-037.md)
38. [FATFS 并发与重入配置：LittleFS 挂载/目录/原子写（对照）](./r07-deepen-sw-03-038.md)
39. [SPI NAND 坏块表与 ECC：磨损均衡与坏块管理（坏块）](./r07-deepen-sw-03-039.md)
40. [SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（高速）](./r07-deepen-sw-03-040.md)
41. [LittleFS 配置与移植：二进制格式与序列化落盘（对照）](./r07-deepen-sw-03-041.md)
42. [FATFS 并发与重入配置：POSIX/stdio 文件 API 与错误处理（校验）](./r07-deepen-sw-03-042.md)
43. [磨损均衡动态与静态：LittleFS 挂载/目录/原子写（验收）](./r07-deepen-sw-03-043.md)
44. [SPIFFS 与 LittleFS 对比：掉电一致性与 fsync/rename 策略（坏块）](./r07-deepen-sw-03-044.md)
45. [LittleFS 元数据与掉电原子性：掉电一致性与 fsync/rename 策略（验收）](./r07-deepen-sw-03-045.md)
46. [Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（满盘）](./r07-deepen-sw-03-046.md)
