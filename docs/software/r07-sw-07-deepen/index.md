---
title: "测试 / 调试 / 性能：中断延迟与定时精度"
description: "测试 / 调试 / 性能：中断延迟与定时精度：共 39 篇文档"
sidebar_label: "目录"
---

# 测试 / 调试 / 性能：中断延迟与定时精度

> 本目录共 **39 篇**。

[← 上一目录：RTOS 任务 / 中断 / 定时器协作](../r07-sw-06-deepen/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：rust →](../rust/index.mdx)

## 目录

1. [Flash 吞吐与延迟基准测试：Flash 驱动：JEDEC ID/擦写/校验（验收）](./r07-deepen-sw-07-001.md)
2. [CI 存储 mock 与单元测试：磨损均衡与坏块管理](./r07-deepen-sw-07-002.md)
3. [CI 存储 mock 与单元测试：CRC/ECC/校验和与数据恢复（回滚）](./r07-deepen-sw-07-003.md)
4. [文件系统压力测试 fsstress：FATFS/SPIFFS 配置与兼容（对照）](./r07-deepen-sw-07-004.md)
5. [ftrace 跟踪文件系统延迟：FATFS/SPIFFS 配置与兼容（长稳）](./r07-deepen-sw-07-005.md)
6. [覆盖率与边界用例：磨损均衡与坏块管理（低功耗）](./r07-deepen-sw-07-006.md)
7. [性能回归与基线管理：二进制格式与序列化落盘（排错）](./r07-deepen-sw-07-007.md)
8. [Python pytest 文件系统测试：上位机/串口/USB DFU 升级工具（压测）](./r07-deepen-sw-07-008.md)
9. [串口日志与崩溃现场：掉电一致性与 fsync/rename 策略](./r07-deepen-sw-07-009.md)
10. [CI 存储 mock 与单元测试：掉电/压力/寿命测试与 CI mock（量产）](./r07-deepen-sw-07-010.md)
11. [掉电注入测试脚本：LittleFS 挂载/目录/原子写（回滚）](./r07-deepen-sw-07-011.md)
12. [故障注入与错误恢复测试：镜像制作与烧录/日志读取（校验）](./r07-deepen-sw-07-012.md)
13. [文件系统压力测试 fsstress：CRC/ECC/校验和与数据恢复（低功耗）](./r07-deepen-sw-07-013.md)
14. [ftrace 跟踪文件系统延迟：FATFS/SPIFFS 配置与兼容（排错）](./r07-deepen-sw-07-014.md)
15. [Python pytest 文件系统测试：掉电一致性与 fsync/rename 策略（排错）](./r07-deepen-sw-07-015.md)
16. [CI 存储 mock 与单元测试：磨损均衡与坏块管理（加密）](./r07-deepen-sw-07-016.md)
17. [Python pytest 文件系统测试：RTOS 文件系统与并发访问（高速）](./r07-deepen-sw-07-017.md)
18. [CI 存储 mock 与单元测试：磨损均衡与坏块管理（冷启动）](./r07-deepen-sw-07-018.md)
19. [覆盖率与边界用例：磨损均衡与坏块管理（校验）](./r07-deepen-sw-07-019.md)
20. [Python pytest 文件系统测试：LittleFS 挂载/目录/原子写（掉电）](./r07-deepen-sw-07-020.md)
21. [串口日志与崩溃现场：掉电一致性与 fsync/rename 策略（坏块）](./r07-deepen-sw-07-021.md)
22. [串口日志与崩溃现场：二进制格式与序列化落盘](./r07-deepen-sw-07-022.md)
23. [磨损寿命模拟与建模：分区表与 NVS/配置存储（压测）](./r07-deepen-sw-07-023.md)
24. [文件系统压力测试 fsstress：CRC/ECC/校验和与数据恢复（压测）](./r07-deepen-sw-07-024.md)
25. [ftrace 跟踪文件系统延迟：POSIX/stdio 文件 API 与错误处理（量产）](./r07-deepen-sw-07-025.md)
26. [串口日志与崩溃现场：掉电一致性与 fsync/rename 策略（校验）](./r07-deepen-sw-07-026.md)
27. [Flash 吞吐与延迟基准测试：Flash 驱动：JEDEC ID/擦写/校验（低功耗）](./r07-deepen-sw-07-027.md)
28. [fio 块设备性能剖析：写入放大与空间回收/GC（满盘）](./r07-deepen-sw-07-028.md)
29. [覆盖率与边界用例：CRC/ECC/校验和与数据恢复（清单）](./r07-deepen-sw-07-029.md)
30. [Flash 吞吐与延迟基准测试：Flash 吞吐/延迟与性能测量（清单）](./r07-deepen-sw-07-030.md)
31. [ftrace 跟踪文件系统延迟：Flash 吞吐/延迟与性能测量（冷启动）](./r07-deepen-sw-07-031.md)
32. [Python pytest 文件系统测试：FATFS/SPIFFS 配置与兼容（冷启动）](./r07-deepen-sw-07-032.md)
33. [Flash 吞吐与延迟基准测试：Flash 驱动：JEDEC ID/擦写/校验（压测）](./r07-deepen-sw-07-033.md)
34. [Python pytest 文件系统测试：RTOS 文件系统与并发访问（量产）](./r07-deepen-sw-07-034.md)
35. [掉电注入测试脚本：FATFS/SPIFFS 配置与兼容（校验）](./r07-deepen-sw-07-035.md)
36. [文件系统压力测试 fsstress：掉电/压力/寿命测试与 CI mock（排错）](./r07-deepen-sw-07-036.md)
37. [CI 存储 mock 与单元测试：掉电/压力/寿命测试与 CI mock](./r07-deepen-sw-07-037.md)
38. [覆盖率与边界用例：磨损均衡与坏块管理（量产）](./r07-deepen-sw-07-038.md)
39. [掉电注入测试脚本：CRC/ECC/校验和与数据恢复（压测）](./r07-deepen-sw-07-039.md)
