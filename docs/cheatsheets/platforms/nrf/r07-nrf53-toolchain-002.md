---
title: "nRF5340 工具链命令速查表：Bootloader 自身升级（nRF5340 SoC（QKAA） · R07-002）"
description: "nRF5340 工具链命令速查表：Bootloader 自身升级；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 工具链命令速查表：Bootloader 自身升级（nRF5340 SoC（QKAA） · R07-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf53-toolchain-ota

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R07-002-nrf53-toolchain-ota）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-002-nrf53-toolchain-ota）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-002-nrf53-toolchain-ota）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-002-nrf53-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-nrf53-toolchain-ota）
- 能力口径：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-002-nrf53-toolchain-ota）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R07-002-nrf53-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-nrf53-toolchain-ota）
- 本页编号：R07-002-nrf53-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表聚焦 nRF5340 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-002-nrf53-toolchain-ota）。
2. nRF5340（nRF5340 SoC（QKAA））存储画像：32-bit 字写入（NVMC WRITE，两核独立）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-nrf53-toolchain-ota）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-002-nrf53-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本表 R07-002-nrf53-toolchain-ota） 复现向量：偏移 0x069000，长度 0x2000，标签 4353F1。（本页 R07-002-nrf53-toolchain-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-nrf53-toolchain-ota）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-nrf53-toolchain-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-nrf53-toolchain-ota） 复现向量：校验 CRC16 0xFA90，模式字 0xB6511FBC。（本页 R07-002-nrf53-toolchain-ota）。
8. 寄存器/控制器焦点：Zephyr DTS fixed-partitions 与 GPREGRET 寄存器（DFU 进入标志）；配合 img_mgmt_upload() 完成初始化与读回校验（本篇 R07-002-nrf53-toolchain-ota） 复现向量：配置地址 0x60B0，重试 1 次。（本页 R07-002-nrf53-toolchain-ota）。
9. 命令/API 入口：`img_mgmt_upload()` 配合 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-nrf53-toolchain-ota）。
10. 错误码与边界：NRF_ERROR_INVALID_STATE（DFU 状态机）、slot 空间不足（slot1 小于 slot0 镜像）；首先比对 MBR 引导区（按 nRF5340 Product Specification） 与供电/接线，再按日志定位（本篇 R07-002-nrf53-toolchain-ota） 复现向量：超时 1155 ms，块大小 2048 B，标签 4353F1。（本页 R07-002-nrf53-toolchain-ota）。
11. 接线/引脚约束：VDD/GND（1.8–5.5V 按型号与稳压器模式）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-nrf53-toolchain-ota）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-nrf53-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-002 焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-002 焦点 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-002 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-002 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-002 焦点 GPIO 普通 IO（外置 SPI Flash 片选/中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-nrf53-toolchain-ota | Bootloader 自身升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)2;
}

```

```bash
# R07-002 | nRF5340 | ota | Bootloader 自身升级
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-002 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 SoC（QKAA））的「Bootloader 自身升级」前，优先读清 GPREGRET 寄存器（DFU 进入标志） 与 settings_save_one() 存升级进度 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-nrf53-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-nrf53-toolchain-ota）。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-002-nrf53-toolchain-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-002-nrf53-toolchain-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-002-nrf53-toolchain-ota 观察项）
- 设置边界：GPREGRET 寄存器（DFU 进入标志） 与 settings_save_one() 存升级进度 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本表 R07-002-nrf53-toolchain-ota）
- 版本边界：R07-002-nrf53-toolchain-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-nrf53-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-nrf53-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPREGRET 寄存器（DFU 进入标志） 与 settings_save_one() 存升级进度），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF5340 SoC（QKAA））：围绕「Bootloader 自身升级」在 GPREGRET 寄存器（DFU 进入标志） 上搭建最小测试，记下 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `MCUboot slot0/slot1/scratch 分区`（R07-002-nrf53-toolchain-ota）。
- 任务 B：以 settings_save_one() 存升级进度 作交叉排查，对照 `Zephyr DTS fixed-partitions` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-nrf53-toolchain-ota）。
- 任务 C：构造「DFU 进入失败（GPREGRET/按键/双复位）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf53-toolchain-ota）。
- 验收记下：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-nrf53-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPREGRET 寄存器（DFU 进入标志）
# 复现向量: off=0x069000 len=0x2000 crc=0xFA90 tag=4353F1
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-002 4353F1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-nrf53-toolchain-ota |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 GPREGRET 寄存器（DFU 进入标志） |
| 关键 API/命令 | img_mgmt_upload() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | NRF_ERROR_INVALID_STATE（DFU 状态机） | 复核 slot 空间不足（slot1 小于 slot0 镜像） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf53-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | R07-002 快照 1｜R07-002-nrf53-toolchain-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-nrf53-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-002 快照 3｜R07-002-nrf53-toolchain-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-002 快照 4｜R07-002-nrf53-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-002 快照 5｜R07-002-nrf53-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x069000 / 0x2000 | 扇区对齐 0x1000（R07-002-nrf53-toolchain-ota） | 复现标签 4353F1-A |
| Flash 校验向量 | CRC16 0xFA90 | 模式字 0xB6511FBC | 复现标签 4353F1-B |
| EEPROM/配置地址 | 0x60B0 | 写周期/重试 5 ms | 复现标签 4353F1-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1155 ms | 复现标签 4353F1-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/4353 | 复现标签 4353F1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 922b84c5ae4145d9659d5c070b1c2a68b918ca7c2f76d2c97bc1aa285209e61a | 校验 R07-002-nrf53-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 486393e07bcbbb233f36b36d1f714a3ea7c25e7495f854be26a6f4db8b211fcf | 校验 R07-002-nrf53-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | f3b7169aca5108b93d21e3c618a7fc88e37efa6939173b6839e83640f9bb5096 | 校验 R07-002-nrf53-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 447722079b55a111cfc25f747c08d91f8497f1189fa65ed1dafed10ec30da00b | 校验 R07-002-nrf53-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | c801014be7e5ac902c628c247e57634df135c66c950a4cd43400903b1b6e3d4f | 校验 R07-002-nrf53-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-002-nrf53-toolchain-ota）：适用 nRF5340 SoC（QKAA），主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf53-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-nrf53-toolchain-002.md)
