---
title: "定时器 / 计数器 / PWM / 输入捕获驱动与时间基准"
description: "定时器 / 计数器 / PWM / 输入捕获驱动与时间基准：共 47 篇文档"
sidebar_label: "目录"
---

# 定时器 / 计数器 / PWM / 输入捕获驱动与时间基准

> 本目录共 **47 篇**。

[← 上一目录：中断服务程序（ISR）设计](../r07-sw-03-deepen/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：rust →](../rust/index.mdx)

## 目录

1. [原子写 temp+fsync+rename 流程：掉电一致性与 fsync/rename 策略（掉电）](./r07-deepen-sw-04-001.md)
2. [CRC32 与 SHA-256 校验落盘：固件打包/签名/差分工具（验收）](./r07-deepen-sw-04-002.md)
3. [保留块与双副本元数据：掉电/压力/寿命测试与 CI mock（高速）](./r07-deepen-sw-04-003.md)
4. [保留块与双副本元数据：掉电一致性与 fsync/rename 策略（验收）](./r07-deepen-sw-04-004.md)
5. [inode 与目录项同步顺序：掉电/压力/寿命测试与 CI mock（排错）](./r07-deepen-sw-04-005.md)
6. [FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock（对照）](./r07-deepen-sw-04-006.md)
7. [ext4 日志模式与掉电一致性：掉电一致性与 fsync/rename 策略（冷启动）](./r07-deepen-sw-04-007.md)
8. [ext4 日志模式与掉电一致性：镜像制作与烧录/日志读取（回滚）](./r07-deepen-sw-04-008.md)
9. [CRC32 与 SHA-256 校验落盘：HTTP/MQTT OTA 下载与断点续传（回滚）](./r07-deepen-sw-04-009.md)
10. [文件系统空间与 ENOSPC 处理：FATFS/SPIFFS 配置与兼容（坏块）](./r07-deepen-sw-04-010.md)
11. [日志追加与循环覆盖：A/B 双分区与 OTA 状态机（压测）](./r07-deepen-sw-04-011.md)
12. [保留块与双副本元数据：掉电/压力/寿命测试与 CI mock（排错）](./r07-deepen-sw-04-012.md)
13. [日志追加与循环覆盖：镜像制作与烧录/日志读取（双分区）](./r07-deepen-sw-04-013.md)
14. [保留块与双副本元数据：掉电一致性与 fsync/rename 策略（双分区）](./r07-deepen-sw-04-014.md)
15. [ext4 断电恢复与 fsck：镜像制作与烧录/日志读取（高速）](./r07-deepen-sw-04-015.md)
16. [文件系统空间与 ENOSPC 处理：镜像制作与烧录/日志读取（回滚）](./r07-deepen-sw-04-016.md)
17. [ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（压测）](./r07-deepen-sw-04-017.md)
18. [校验块与纠删码入门：磨损均衡与坏块管理（回滚）](./r07-deepen-sw-04-018.md)
19. [FAT32 目录项与簇链撕裂：掉电一致性与 fsync/rename 策略](./r07-deepen-sw-04-019.md)
20. [保留块与双副本元数据：掉电/压力/寿命测试与 CI mock（校验）](./r07-deepen-sw-04-020.md)
21. [inode 与目录项同步顺序：掉电/压力/寿命测试与 CI mock（坏块）](./r07-deepen-sw-04-021.md)
22. [校验块与纠删码入门：Flash 吞吐/延迟与性能测量（高速）](./r07-deepen-sw-04-022.md)
23. [FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock（验收）](./r07-deepen-sw-04-023.md)
24. [ext4 断电恢复与 fsck：LittleFS 挂载/目录/原子写（满盘）](./r07-deepen-sw-04-024.md)
25. [copy-on-write 与 Btrfs 快照：掉电一致性与 fsync/rename 策略（回滚）](./r07-deepen-sw-04-025.md)
26. [LittleFS 日志结构与提交：CRC/ECC/校验和与数据恢复（高速）](./r07-deepen-sw-04-026.md)
27. [文件系统空间与 ENOSPC 处理：二进制格式与序列化落盘（清单）](./r07-deepen-sw-04-027.md)
28. [FAT32 目录项与簇链撕裂：掉电一致性与 fsync/rename 策略（加密）](./r07-deepen-sw-04-028.md)
29. [校验块与纠删码入门：Flash 驱动：JEDEC ID/擦写/校验（校验）](./r07-deepen-sw-04-029.md)
30. [校验块与纠删码入门：CRC/ECC/校验和与数据恢复（掉电）](./r07-deepen-sw-04-030.md)
31. [文件系统空间与 ENOSPC 处理：FATFS/SPIFFS 配置与兼容（低功耗）](./r07-deepen-sw-04-031.md)
32. [ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（坏块）](./r07-deepen-sw-04-032.md)
33. [copy-on-write 与 Btrfs 快照：CRC/ECC/校验和与数据恢复](./r07-deepen-sw-04-033.md)
34. [copy-on-write 与 Btrfs 快照：写入放大与空间回收/GC（低功耗）](./r07-deepen-sw-04-034.md)
35. [原子写 temp+fsync+rename 流程：掉电一致性与 fsync/rename 策略（坏块）](./r07-deepen-sw-04-035.md)
36. [ext4 断电恢复与 fsck：LittleFS 挂载/目录/原子写（坏块）](./r07-deepen-sw-04-036.md)
37. [日志追加与循环覆盖：CRC/ECC/校验和与数据恢复（长稳）](./r07-deepen-sw-04-037.md)
38. [原子写 temp+fsync+rename 流程：POSIX/stdio 文件 API 与错误处理](./r07-deepen-sw-04-038.md)
39. [保留块与双副本元数据：A/B 双分区与 OTA 状态机（坏块）](./r07-deepen-sw-04-039.md)
40. [LittleFS 日志结构与提交：掉电一致性与 fsync/rename 策略（对照）](./r07-deepen-sw-04-040.md)
41. [inode 与目录项同步顺序：掉电一致性与 fsync/rename 策略（满盘）](./r07-deepen-sw-04-041.md)
42. [ext4 日志模式与掉电一致性：镜像制作与烧录/日志读取（高速）](./r07-deepen-sw-04-042.md)
43. [文件系统空间与 ENOSPC 处理：镜像制作与烧录/日志读取（高速）](./r07-deepen-sw-04-043.md)
44. [原子写 temp+fsync+rename 流程：掉电/压力/寿命测试与 CI mock（高速）](./r07-deepen-sw-04-044.md)
45. [日志追加与循环覆盖：CRC/ECC/校验和与数据恢复（冷启动）](./r07-deepen-sw-04-045.md)
46. [CRC32 与 SHA-256 校验落盘：HTTP/MQTT OTA 下载与断点续传（高速）](./r07-deepen-sw-04-046.md)
47. [原子写 temp+fsync+rename 流程：LittleFS 挂载/目录/原子写（校验）](./r07-deepen-sw-04-047.md)
