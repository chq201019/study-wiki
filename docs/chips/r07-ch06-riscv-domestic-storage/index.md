---
title: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照"
description: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照：共 50 篇文档"
sidebar_label: "目录"
---

# RISC-V 与国产 MCU 中断 / GPIO / 定时器对照

> 本目录共 **50 篇**。

[← 上一目录：AVR / 8051 / MSP430 中断、定时器与低功耗](../r07-ch05-avr-8051-msp430-storage/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r07-ch-01-deepen/index.md)

## 目录

1. [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（双分区）](./001-spi-flash-10-15-cross-series-storage-diff.md)
2. [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级](./002-spi-flash-10-05-usb-dfu-iap-map.md)
3. [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（掉电）](./003-spi-flash-10-05-usb-dfu-iap-map.md)
4. [GD32F303 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（回滚）](./004-eeprom-04-01-internal-flash-map.md)
5. [CH32V307 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（加密）](./005-spi-flash-01-01-internal-flash-map.md)
6. [GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（量产）](./006-ota-09-05-usb-dfu-iap-map.md)
7. [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（压测）](./007-spi-flash-10-05-usb-dfu-iap-map.md)
8. [国产 MCU Flash 质量与寿命：跨系列存储差异对照（高速）](./008-spi-flash-11-15-cross-series-storage-diff.md)
9. [GD32F407 QSPI/EXMC 与 SDIO：跨系列存储差异对照（排错）](./009-spi-flash-05-15-cross-series-storage-diff.md)
10. [CH32V307 QSPI 与 SDIO 存储：MCUboot/Bootloader 与回滚（低功耗）](./010-sdcard-02-09-mcuboot-rollback-map.md)
11. [GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（低功耗）](./011-ota-09-05-usb-dfu-iap-map.md)
12. [GD32VF103 RISC-V Flash 与 OTA：内部 Flash 映射与页/扇区（验收）](./012-ota-09-01-internal-flash-map.md)
13. [CH32V307 QSPI 与 SDIO 存储：擦写时间与性能基线（量产）](./013-sdcard-02-19-erase-time-perf-baseline.md)
14. [HC32F460 内部 Flash 与 QSPI：SDIO/SDMMC 与 SD 卡（高速）](./014-spi-flash-07-04-sdio-sdmmc-map.md)
15. [国产 MCU 与 STM32/ESP 替代对照：MCUboot/Bootloader 与回滚（长稳）](./015-spi-flash-10-09-mcuboot-rollback-map.md)
16. [GD32F303 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（掉电）](./016-eeprom-04-01-internal-flash-map.md)
17. [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（低功耗）](./017-spi-flash-10-15-cross-series-storage-diff.md)
18. [CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（冷启动）](./018-spi-flash-01-10-secureboot-efuse-map.md)
19. [GD32F407 QSPI/EXMC 与 SDIO：外部 QSPI/OSPI 接口（坏块）](./019-spi-flash-05-03-external-qspi-ospi.md)
20. [HC32F460 内部 Flash 与 QSPI：SDIO/SDMMC 与 SD 卡（压测）](./020-spi-flash-07-04-sdio-sdmmc-map.md)
21. [CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（满盘）](./021-sdcard-02-13-linux-mtd-fs-map.md)
22. [HC32F460 内部 Flash 与 QSPI：MTD/UBI/UBIFS/ext4 支持（掉电）](./022-spi-flash-07-13-linux-mtd-fs-map.md)
23. [国产 MCU 与 STM32/ESP 替代对照：外部 QSPI/OSPI 接口（坏块）](./023-spi-flash-10-03-external-qspi-ospi.md)
24. [BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（高速）](./024-ota-08-13-linux-mtd-fs-map.md)
25. [国产 MCU Flash 质量与寿命：跨系列存储差异对照（冷启动）](./025-spi-flash-11-15-cross-series-storage-diff.md)
26. [国产 MCU 与 STM32/ESP 替代对照：擦写时间与性能基线（量产）](./026-spi-flash-10-19-erase-time-perf-baseline.md)
27. [GD32F407 QSPI/EXMC 与 SDIO：跨系列存储差异对照（满盘）](./027-spi-flash-05-15-cross-series-storage-diff.md)
28. [国产 MCU 与 STM32/ESP 替代对照：内部 Flash 映射与页/扇区（长稳）](./028-spi-flash-10-01-internal-flash-map.md)
29. [GD32VF103 RISC-V Flash 与 OTA：QSPI 内存映射与 XIP（高速）](./029-ota-09-12-qspi-xip-map.md)
30. [国产 MCU Flash 质量与寿命：跨系列存储差异对照（校验）](./030-spi-flash-11-15-cross-series-storage-diff.md)
31. [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（冷启动）](./031-spi-flash-10-15-cross-series-storage-diff.md)
32. [国产 MCU 与 STM32/ESP 替代对照：内部 Flash 映射与页/扇区（校验）](./032-spi-flash-10-01-internal-flash-map.md)
33. [CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（坏块）](./033-sdcard-02-13-linux-mtd-fs-map.md)
34. [CH32V307 QSPI 与 SDIO 存储：外部 QSPI/OSPI 接口（清单）](./034-sdcard-02-03-external-qspi-ospi.md)
35. [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（低功耗）](./035-spi-flash-10-05-usb-dfu-iap-map.md)
36. [GD32F407 QSPI/EXMC 与 SDIO：USB DFU/IAP/ISP 升级（掉电）](./036-spi-flash-05-05-usb-dfu-iap-map.md)
37. [BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（低功耗）](./037-ota-08-13-linux-mtd-fs-map.md)
38. [GD32F407 QSPI/EXMC 与 SDIO：QSPI 内存映射与 XIP（排错）](./038-spi-flash-05-12-qspi-xip-map.md)
39. [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（回滚）](./039-spi-flash-10-05-usb-dfu-iap-map.md)
40. [GD32H759 OSPI 与双 Bank：分区表与双 Bank 启动（满盘）](./040-spi-flash-06-06-partition-dualbank-map.md)
41. [HC32F460 内部 Flash 与 QSPI：QSPI 内存映射与 XIP（满盘）](./041-spi-flash-07-12-qspi-xip-map.md)
42. [国产 MCU 与 STM32/ESP 替代对照：时钟/供电与 Flash 写功耗（冷启动）](./042-spi-flash-10-17-clock-power-flash-write.md)
43. [GD32H759 OSPI 与双 Bank：外部 QSPI/OSPI 接口（回滚）](./043-spi-flash-06-03-external-qspi-ospi.md)
44. [CH32V307 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（冷启动）](./044-spi-flash-01-01-internal-flash-map.md)
45. [国产 MCU 与 STM32/ESP 替代对照：时钟/供电与 Flash 写功耗（坏块）](./045-spi-flash-10-17-clock-power-flash-write.md)
46. [CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（掉电）](./046-spi-flash-01-10-secureboot-efuse-map.md)
47. [GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（回滚）](./047-eeprom-04-02-eeprom-config-area.md)
48. [HC32F460 内部 Flash 与 QSPI：外部 QSPI/OSPI 接口（验收）](./048-spi-flash-07-03-external-qspi-ospi.md)
49. [CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（校验）](./049-sdcard-02-13-linux-mtd-fs-map.md)
50. [CH32V208 BLE OTA 与分区：MCUboot/Bootloader 与回滚（低功耗）](./050-ota-03-09-mcuboot-rollback-map.md)
