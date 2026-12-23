---
title: "nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时"
description: "nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时：共 35 篇文档"
sidebar_label: "目录"
---

# nRF52/53/54 GPIO / GPIOTE / PPI 与低功耗定时

> 本目录共 **35 篇**。

[← 上一目录：RP2040/RP2350 GPIO / IO_IRQ / 定时器与低功耗](../r05-ch03-rp2040-network/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r05-ch-01-deepen/index.md)

## 目录

1. [nRF70 系列 Wi-Fi 6 协处理器：供电域与射频峰值电流（排错）](./001-wifi-05-09-power-domain-rf.md)
2. [nRF70 系列 Wi-Fi 6 协处理器：低功耗域与唤醒源（配网）](./002-wifi-05-08-lowpower-wake.md)
3. [nRF52840 BLE 5/802.15.4：协议栈支持矩阵（量产）](./003-ble-01-02-stack-support-matrix.md)
4. [nRF5340 双核无线 SoC：网络协议栈与内存（实战）](./004-ble-02-13-net-stack-ram.md)
5. [nRF9160 LTE-M/NB-IoT + GNSS：固件/SDK 版本对照（复盘）](./005-lorawan-04-19-sdk-version-map.md)
6. [nRF9160 LTE-M/NB-IoT + GNSS：SPI/UART 外接模组（认证）](./006-lorawan-04-11-spi-uart-module.md)
7. [nRF9160 LTE-M/NB-IoT + GNSS：实测基线与验收（实战）](./007-lorawan-04-20-measured-baseline.md)
8. [nRF70 系列 Wi-Fi 6 协处理器：中断/DMA 与收发描述符（复盘）](./008-wifi-05-07-irq-dma-desc.md)
9. [nRF70 系列 Wi-Fi 6 协处理器：HAL/LL/SDK API 映射（认证）](./009-wifi-05-16-hal-ll-sdk-map.md)
10. [nRF52840 BLE 5/802.15.4：以太网 MAC/PHY 接口（进阶）](./010-ble-01-10-eth-mac-phy.md)
11. [nRF5340 双核无线 SoC：BLE/802.15.4 共存（对照）](./011-ble-02-12-ble-802154-coex.md)
12. [nRF54L15 低功耗 BLE 5.4：无线外设实例与通道（抓包）](./012-ble-03-01-wireless-instances.md)
13. [nRF70 系列 Wi-Fi 6 协处理器：SPI/UART 外接模组](./013-wifi-05-11-spi-uart-module.md)
14. [nRF54L15 低功耗 BLE 5.4：中断/DMA 与收发描述符（清单）](./014-ble-03-07-irq-dma-desc.md)
15. [nRF5340 双核无线 SoC：PCB 天线/净空约束（低功耗）](./015-ble-02-18-pcb-antenna-layout.md)
16. [nRF52840 BLE 5/802.15.4：固件/SDK 版本对照（多节点）](./016-ble-01-19-sdk-version-map.md)
17. [nRF5340 双核无线 SoC：协议栈支持矩阵（验收）](./017-ble-02-02-stack-support-matrix.md)
18. [nRF5340 双核无线 SoC：低功耗域与唤醒源（弱网）](./018-ble-02-08-lowpower-wake.md)
19. [nRF5340 双核无线 SoC：时钟树与射频时钟（安全）](./019-ble-02-05-clock-tree-rf.md)
20. [nRF5340 双核无线 SoC：SPI/UART 外接模组（排错）](./020-ble-02-11-spi-uart-module.md)
21. [nRF70 系列 Wi-Fi 6 协处理器：电气阈值与射频功率（配网）](./021-wifi-05-17-electrical-rf-power.md)
22. [nRF5340 双核无线 SoC：供电域与射频峰值电流（量产）](./022-ble-02-09-power-domain-rf.md)
23. [nRF9160 LTE-M/NB-IoT + GNSS：网络协议栈与内存（排错）](./023-lorawan-04-13-net-stack-ram.md)
24. [nRF70 系列 Wi-Fi 6 协处理器：BLE/802.15.4 共存（配网）](./024-wifi-05-12-ble-802154-coex.md)
25. [nRF52840 BLE 5/802.15.4：中断/DMA 与收发描述符（量产）](./025-ble-01-07-irq-dma-desc.md)
26. [nRF70 系列 Wi-Fi 6 协处理器：PCB 天线/净空约束（实战）](./026-wifi-05-18-pcb-antenna-layout.md)
27. [nRF52840 BLE 5/802.15.4：电气阈值与射频功率（复盘）](./027-ble-01-17-electrical-rf-power.md)
28. [nRF5340 双核无线 SoC：电气阈值与射频功率（认证）](./028-ble-02-17-electrical-rf-power.md)
29. [nRF5340 双核无线 SoC：引脚复用与天线引脚（进阶）](./029-ble-02-06-pinmux-antenna.md)
30. [nRF9160 LTE-M/NB-IoT + GNSS：电气阈值与射频功率（对照）](./030-lorawan-04-17-electrical-rf-power.md)
31. [nRF70 系列 Wi-Fi 6 协处理器：安全单元与密钥存储（抓包）](./031-wifi-05-14-sec-key-storage.md)
32. [nRF5340 双核无线 SoC：MAC/PHY 与帧过滤](./032-ble-02-04-mac-phy-filter.md)
33. [nRF9160 LTE-M/NB-IoT + GNSS：MAC/PHY 与帧过滤（清单）](./033-lorawan-04-04-mac-phy-filter.md)
34. [nRF9160 LTE-M/NB-IoT + GNSS：引脚复用与天线引脚（低功耗）](./034-lorawan-04-06-pinmux-antenna.md)
35. [nRF5340 双核无线 SoC：跨系列移植对照（多节点）](./035-ble-02-15-cross-series-porting.md)
