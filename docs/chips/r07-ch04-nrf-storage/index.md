---
title: "nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时"
description: "nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时：共 35 篇文档"
sidebar_label: "目录"
---

# nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时

> 本目录共 **35 篇**。

[← 上一目录：RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗](../r07-ch03-rp2040-rp2350-storage/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r07-ch-01-deepen/index.md)

## 目录

1. [nRF52840 外部 QSPI Flash：擦写时间与性能基线（清单）](./001-spi-flash-03-19-erase-time-perf-baseline.md)
2. [nRF52840 FDS 与 Settings：NVS/Settings/FDS 键值存储（对照）](./002-eeprom-02-08-nvs-settings-map.md)
3. [nRF52840 BLE OTA 与 SMP：MCUboot/Bootloader 与回滚（验收）](./003-ota-05-09-mcuboot-rollback-map.md)
4. [nRF52840 FDS 与 Settings：时钟/供电与 Flash 写功耗（回滚）](./004-eeprom-02-17-clock-power-flash-write.md)
5. [nRF52 Zephyr NVS 与设置：擦写时间与性能基线（校验）](./005-eeprom-10-19-erase-time-perf-baseline.md)
6. [nRF52840 BLE OTA 与 SMP：MCUboot/Bootloader 与回滚（对照）](./006-ota-05-09-mcuboot-rollback-map.md)
7. [nRF54L15 RRAM 与存储：勘误与存储限制（压测）](./007-eeprom-08-16-errata-storage-limit.md)
8. [nRF52840 FDS 与 Settings：NVS/Settings/FDS 键值存储（加密）](./008-eeprom-02-08-nvs-settings-map.md)
9. [nRF52 外部 Flash LittleFS 性能：勘误与存储限制（低功耗）](./009-filesystem-12-16-errata-storage-limit.md)
10. [nRF52840 外部 QSPI Flash：外部 QSPI/OSPI 接口（长稳）](./010-spi-flash-03-03-external-qspi-ospi.md)
11. [nRF52840 FDS 与 Settings：时钟/供电与 Flash 写功耗（坏块）](./011-eeprom-02-17-clock-power-flash-write.md)
12. [nRF52840 外部 QSPI Flash：擦写时间与性能基线（满盘）](./012-spi-flash-03-19-erase-time-perf-baseline.md)
13. [nRF54L15 RRAM 与存储：擦写时间与性能基线（低功耗）](./013-eeprom-08-19-erase-time-perf-baseline.md)
14. [nRF54L15 MCUboot 与 OTA：分区表与双 Bank 启动（满盘）](./014-ota-09-06-partition-dualbank-map.md)
15. [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（长稳）](./015-filesystem-12-12-qspi-xip-map.md)
16. [nRF52840 外部 QSPI Flash：擦写时间与性能基线（冷启动）](./016-spi-flash-03-19-erase-time-perf-baseline.md)
17. [nRF52 Zephyr NVS 与设置：LittleFS/FATFS/SPIFFS 支持（验收）](./017-eeprom-10-07-fs-support-map.md)
18. [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（坏块）](./018-filesystem-12-07-fs-support-map.md)
19. [nRF52 外部 Flash LittleFS 性能：坏块/ECC/数据保留规格（压测）](./019-filesystem-12-18-badblock-ecc-retention.md)
20. [nRF54L15 RRAM 与存储：内部 Flash 映射与页/扇区（满盘）](./020-eeprom-08-01-internal-flash-map.md)
21. [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（高速）](./021-filesystem-12-07-fs-support-map.md)
22. [nRF52840 外部 QSPI Flash：擦写时间与性能基线（坏块）](./022-spi-flash-03-19-erase-time-perf-baseline.md)
23. [nRF52840 MCUboot 与 USB DFU：安全启动/eFuse/签名校验（排错）](./023-ota-04-10-secureboot-efuse-map.md)
24. [nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（加密）](./024-filesystem-07-17-clock-power-flash-write.md)
25. [nRF52840 BLE OTA 与 SMP：U-Boot 环境与 rootfs 升级（掉电）](./025-ota-05-14-uboot-rootfs-map.md)
26. [nRF52 Zephyr NVS 与设置：NVS/Settings/FDS 键值存储（量产）](./026-eeprom-10-08-nvs-settings-map.md)
27. [nRF52 Zephyr NVS 与设置：分区表与双 Bank 启动（校验）](./027-eeprom-10-06-partition-dualbank-map.md)
28. [nRF54L15 MCUboot 与 OTA：分区表与双 Bank 启动（验收）](./028-ota-09-06-partition-dualbank-map.md)
29. [nRF52 外部 Flash LittleFS 性能：擦写时间与性能基线（清单）](./029-filesystem-12-19-erase-time-perf-baseline.md)
30. [nRF5340 双核 Flash 与 IPC：U-Boot 环境与 rootfs 升级（掉电）](./030-ota-06-14-uboot-rootfs-map.md)
31. [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（高速）](./031-filesystem-12-12-qspi-xip-map.md)
32. [nRF54L15 MCUboot 与 OTA：勘误与存储限制（掉电）](./032-ota-09-16-errata-storage-limit.md)
33. [nRF52 Zephyr NVS 与设置：NVS/Settings/FDS 键值存储（低功耗）](./033-eeprom-10-08-nvs-settings-map.md)
34. [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（冷启动）](./034-filesystem-12-12-qspi-xip-map.md)
35. [nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（量产）](./035-ota-06-12-qspi-xip-map.md)
