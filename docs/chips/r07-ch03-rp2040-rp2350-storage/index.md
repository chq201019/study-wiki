---
title: "RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗"
description: "RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗：共 40 篇文档"
sidebar_label: "目录"
---

# RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗

> 本目录共 **40 篇**。

[← 上一目录：ESP 家族 GPIO 矩阵 / 中断 / GPTimer / LEDC 与唤醒](../r07-ch02-esp-storage/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r07-ch-01-deepen/index.md)

## 目录

1. [RP2040 MicroPython 存储：实测基线与验收（坏块）](./001-filesystem-05-20-measured-storage-baseline.md)
2. [RP2040 XIP Flash 与缓存：外部 QSPI/OSPI 接口（回滚）](./002-spi-flash-01-03-external-qspi-ospi.md)
3. [RP2040 MicroPython 存储：SDIO/SDMMC 与 SD 卡（压测）](./003-filesystem-05-04-sdio-sdmmc-map.md)
4. [RP2040 MicroPython 存储：实测基线与验收（长稳）](./004-filesystem-05-20-measured-storage-baseline.md)
5. [RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（验收）](./005-sdcard-10-13-linux-mtd-fs-map.md)
6. [RP2040 XIP Flash 与缓存：擦写时间与性能基线（坏块）](./006-spi-flash-01-19-erase-time-perf-baseline.md)
7. [RP2040 MicroPython 存储：时钟/供电与 Flash 写功耗（量产）](./007-filesystem-05-17-clock-power-flash-write.md)
8. [RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（验收）](./008-filesystem-05-13-linux-mtd-fs-map.md)
9. [RP2040 Pico SDK flash API：QSPI 内存映射与 XIP（坏块）](./009-spi-flash-09-12-qspi-xip-map.md)
10. [RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（清单）](./010-ota-02-05-usb-dfu-iap-map.md)
11. [RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（加密）](./011-filesystem-05-13-linux-mtd-fs-map.md)
12. [RP2350 A/B 安全启动与签名：MCUboot/Bootloader 与回滚（高速）](./012-ota-08-09-mcuboot-rollback-map.md)
13. [RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级](./013-ota-02-05-usb-dfu-iap-map.md)
14. [RP2040 Flash 读写 API：擦写时间与性能基线（排错）](./014-spi-flash-03-19-erase-time-perf-baseline.md)
15. [RP2040 Bootrom 与 UF2：内部 Flash 映射与页/扇区（清单）](./015-ota-02-01-internal-flash-map.md)
16. [RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（坏块）](./016-ota-02-05-usb-dfu-iap-map.md)
17. [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（高速）](./017-spi-flash-07-03-external-qspi-ospi.md)
18. [RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（回滚）](./018-sdcard-10-13-linux-mtd-fs-map.md)
19. [RP2040 双分区 OTA 设计：分区表与双 Bank 启动（冷启动）](./019-ota-06-06-partition-dualbank-map.md)
20. [RP2040 MicroPython 存储：SDIO/SDMMC 与 SD 卡（回滚）](./020-filesystem-05-04-sdio-sdmmc-map.md)
21. [RP2040 Pico SDK flash API：外部 QSPI/OSPI 接口（高速）](./021-spi-flash-09-03-external-qspi-ospi.md)
22. [RP2350 A/B 安全启动与签名：MCUboot/Bootloader 与回滚（回滚）](./022-ota-08-09-mcuboot-rollback-map.md)
23. [RP2040 固件大小与链接脚本：外部 QSPI/OSPI 接口（满盘）](./023-ota-11-03-external-qspi-ospi.md)
24. [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（压测）](./024-spi-flash-07-03-external-qspi-ospi.md)
25. [RP2040 XIP Flash 与缓存：QSPI 内存映射与 XIP（对照）](./025-spi-flash-01-12-qspi-xip-map.md)
26. [RP2040 固件大小与链接脚本：外部 QSPI/OSPI 接口（低功耗）](./026-ota-11-03-external-qspi-ospi.md)
27. [RP2040 LittleFS 与 SD 卡：MTD/UBI/UBIFS/ext4 支持（满盘）](./027-filesystem-04-13-linux-mtd-fs-map.md)
28. [RP2040 MicroPython 存储：LittleFS/FATFS/SPIFFS 支持（回滚）](./028-filesystem-05-07-fs-support-map.md)
29. [RP2040 Flash 读写 API：外部 QSPI/OSPI 接口（低功耗）](./029-spi-flash-03-03-external-qspi-ospi.md)
30. [RP2350 A/B 安全启动与签名：分区表与双 Bank 启动（低功耗）](./030-ota-08-06-partition-dualbank-map.md)
31. [RP2040 双分区 OTA 设计：分区表与双 Bank 启动（加密）](./031-ota-06-06-partition-dualbank-map.md)
32. [RP2350 QSPI/OSPI 与 4 MB Flash：分区表与双 Bank 启动](./032-spi-flash-07-06-partition-dualbank-map.md)
33. [RP2040 XIP Flash 与缓存：QSPI 内存映射与 XIP（坏块）](./033-spi-flash-01-12-qspi-xip-map.md)
34. [RP2040 固件大小与链接脚本：LittleFS/FATFS/SPIFFS 支持（加密）](./034-ota-11-07-fs-support-map.md)
35. [RP2350 A/B 安全启动与签名：安全启动/eFuse/签名校验（满盘）](./035-ota-08-10-secureboot-efuse-map.md)
36. [RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（低功耗）](./036-filesystem-05-13-linux-mtd-fs-map.md)
37. [RP2040 XIP Flash 与缓存：外部 QSPI/OSPI 接口（对照）](./037-spi-flash-01-03-external-qspi-ospi.md)
38. [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（长稳）](./038-spi-flash-07-03-external-qspi-ospi.md)
39. [RP2040 Flash 读写 API：QSPI 内存映射与 XIP](./039-spi-flash-03-12-qspi-xip-map.md)
40. [RP2350 Pico 2 SD 卡与 PSRAM：USB DFU/IAP/ISP 升级（对照）](./040-sdcard-10-05-usb-dfu-iap-map.md)
