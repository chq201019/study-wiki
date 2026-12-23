---
title: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照"
description: "RISC-V 与国产 MCU 中断 / GPIO / 定时器对照：共 50 篇文档"
sidebar_label: "目录"
---

# RISC-V 与国产 MCU 中断 / GPIO / 定时器对照

> 本目录共 **50 篇**。

[← 上一目录：AVR / 8051 / MSP430 中断、定时器与低功耗](../r05-ch05-avr-8051-msp-network/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：STM32 全系 GPIO / EXTI / NVIC / TIM 与低功耗 →](../r05-ch-01-deepen/index.md)

## 目录

1. [BL808 三核 AIoT SoC：射频寄存器与校准（对照）](./001-ble-05-03-rf-reg-calibration.md)
2. [BL602 Wi-Fi/BLE RISC-V：跨系列移植对照（抓包）](./002-wifi-04-15-cross-series-porting.md)
3. [GD32F303/GD32H7 以太网与模组：射频寄存器与校准](./003-ethernet-01-03-rf-reg-calibration.md)
4. [CH32V307 RISC-V 以太网：固件/SDK 版本对照（清单）](./004-ethernet-02-19-sdk-version-map.md)
5. [BL602 Wi-Fi/BLE RISC-V：实测基线与验收（低功耗）](./005-wifi-04-20-measured-baseline.md)
6. [BL602 Wi-Fi/BLE RISC-V：供电域与射频峰值电流（多节点）](./006-wifi-04-09-power-domain-rf.md)
7. [CH32V208 BLE+以太网：协议栈支持矩阵（验收）](./007-ble-03-02-stack-support-matrix.md)
8. [BL602 Wi-Fi/BLE RISC-V：引脚复用与天线引脚（弱网）](./008-wifi-04-06-pinmux-antenna.md)
9. [GD32F303/GD32H7 以太网与模组：跨系列移植对照（安全）](./009-ethernet-01-15-cross-series-porting.md)
10. [BL602 Wi-Fi/BLE RISC-V：电气阈值与射频功率（排错）](./010-wifi-04-17-electrical-rf-power.md)
11. [GD32F303/GD32H7 以太网与模组：固件/SDK 版本对照](./011-ethernet-01-19-sdk-version-map.md)
12. [BL808 三核 AIoT SoC：SPI/UART 外接模组（量产）](./012-ble-05-11-spi-uart-module.md)
13. [CH32V208 BLE+以太网：跨系列移植对照（实战）](./013-ble-03-15-cross-series-porting.md)
14. [BL602 Wi-Fi/BLE RISC-V：SPI/UART 外接模组](./014-wifi-04-11-spi-uart-module.md)
15. [CH32V307 RISC-V 以太网：SPI/UART 外接模组（量产）](./015-ethernet-02-11-spi-uart-module.md)
16. [BL602 Wi-Fi/BLE RISC-V：射频寄存器与校准（实战）](./016-wifi-04-03-rf-reg-calibration.md)
17. [CH32V208 BLE+以太网：PCB 天线/净空约束（复盘）](./017-ble-03-18-pcb-antenna-layout.md)
18. [BL602 Wi-Fi/BLE RISC-V：HAL/LL/SDK API 映射（认证）](./018-wifi-04-16-hal-ll-sdk-map.md)
19. [BL808 三核 AIoT SoC：安全单元与密钥存储（进阶）](./019-ble-05-14-sec-key-storage.md)
20. [GD32F303/GD32H7 以太网与模组：网络协议栈与内存（对照）](./020-ethernet-01-13-net-stack-ram.md)
21. [GD32F303/GD32H7 以太网与模组：实测基线与验收（抓包）](./021-ethernet-01-20-measured-baseline.md)
22. [GD32F303/GD32H7 以太网与模组：PCB 天线/净空约束](./022-ethernet-01-18-pcb-antenna-layout.md)
23. [CH32V307 RISC-V 以太网：跨系列移植对照（清单）](./023-ethernet-02-15-cross-series-porting.md)
24. [BL808 三核 AIoT SoC：MAC/PHY 与帧过滤（低功耗）](./024-ble-05-04-mac-phy-filter.md)
25. [BL602 Wi-Fi/BLE RISC-V：PCB 天线/净空约束（多节点）](./025-wifi-04-18-pcb-antenna-layout.md)
26. [BL808 三核 AIoT SoC：协议栈支持矩阵（验收）](./026-ble-05-02-stack-support-matrix.md)
27. [CH32V208 BLE+以太网：SPI/UART 外接模组（弱网）](./027-ble-03-11-spi-uart-module.md)
28. [CH32V208 BLE+以太网：安全单元与密钥存储（安全）](./028-ble-03-14-sec-key-storage.md)
29. [GD32F303/GD32H7 以太网与模组：SPI/UART 外接模组（排错）](./029-ethernet-01-11-spi-uart-module.md)
30. [CH32V208 BLE+以太网：实测基线与验收（弱网）](./030-ble-03-20-measured-baseline.md)
31. [CH32V208 BLE+以太网：低功耗域与唤醒源（安全）](./031-ble-03-08-lowpower-wake.md)
32. [BL602 Wi-Fi/BLE RISC-V：以太网 MAC/PHY 接口（排错）](./032-wifi-04-10-eth-mac-phy.md)
33. [CH32V307 RISC-V 以太网：中断/DMA 与收发描述符](./033-ethernet-02-07-irq-dma-desc.md)
34. [CH32V208 BLE+以太网：中断/DMA 与收发描述符（量产）](./034-ble-03-07-irq-dma-desc.md)
35. [GD32F303/GD32H7 以太网与模组：HAL/LL/SDK API 映射（实战）](./035-ethernet-01-16-hal-ll-sdk-map.md)
36. [CH32V307 RISC-V 以太网：无线外设实例与通道（复盘）](./036-ethernet-02-01-wireless-instances.md)
37. [CH32V208 BLE+以太网：供电域与射频峰值电流（认证）](./037-ble-03-09-power-domain-rf.md)
38. [BL602 Wi-Fi/BLE RISC-V：网络协议栈与内存（进阶）](./038-wifi-04-13-net-stack-ram.md)
39. [GD32F303/GD32H7 以太网与模组：时钟树与射频时钟（对照）](./039-ethernet-01-05-clock-tree-rf.md)
40. [BL808 三核 AIoT SoC：PCB 天线/净空约束（抓包）](./040-ble-05-18-pcb-antenna-layout.md)
41. [CH32V208 BLE+以太网：网络协议栈与内存](./041-ble-03-13-net-stack-ram.md)
42. [GD32F303/GD32H7 以太网与模组：协议栈支持矩阵（清单）](./042-ethernet-01-02-stack-support-matrix.md)
43. [BL808 三核 AIoT SoC：无线外设实例与通道（低功耗）](./043-ble-05-01-wireless-instances.md)
44. [BL808 三核 AIoT SoC：BLE/802.15.4 共存（多节点）](./044-ble-05-12-ble-802154-coex.md)
45. [CH32V208 BLE+以太网：时钟树与射频时钟（验收）](./045-ble-03-05-clock-tree-rf.md)
46. [GD32F303/GD32H7 以太网与模组：以太网 MAC/PHY 接口（低功耗）](./046-ethernet-01-10-eth-mac-phy.md)
47. [BL808 三核 AIoT SoC：中断/DMA 与收发描述符（多节点）](./047-ble-05-07-irq-dma-desc.md)
48. [CH32V307 RISC-V 以太网：时钟树与射频时钟（验收）](./048-ethernet-02-05-clock-tree-rf.md)
49. [CH32V208 BLE+以太网：MAC/PHY 与帧过滤（弱网）](./049-ble-03-04-mac-phy-filter.md)
50. [CH32V208 BLE+以太网：HAL/LL/SDK API 映射（安全）](./050-ble-03-16-hal-ll-sdk-map.md)
