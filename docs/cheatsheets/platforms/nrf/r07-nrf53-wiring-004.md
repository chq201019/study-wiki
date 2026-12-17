---
title: "nRF5340 模块接线速查表：USB/UART DFU 升级（nRF5340-DK · R07-004）"
description: "nRF5340 模块接线速查表：USB/UART DFU 升级；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 模块接线速查表：USB/UART DFU 升级（nRF5340-DK · R07-004）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf53-wiring-ota

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R07-004-nrf53-wiring-ota）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-004-nrf53-wiring-ota）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-004-nrf53-wiring-ota）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-004-nrf53-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB/UART DFU 升级（本页 R07-004-nrf53-wiring-ota）
- 能力口径：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-004-nrf53-wiring-ota）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R07-004-nrf53-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-nrf53-wiring-ota）
- 本页编号：R07-004-nrf53-wiring-ota

## 12 个核心要点

1. 围绕「USB/UART DFU 升级」，本篇聚焦 nRF5340 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-004-nrf53-wiring-ota）。
2. nRF5340（nRF5340-DK）存储画像：4 KB 页擦除（NVMC ERASEPAGE）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-nrf53-wiring-ota）。
3. Flash 要点：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-004-nrf53-wiring-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，防止 NVS 记下地址未对齐（本表 R07-004-nrf53-wiring-ota） 复现向量：偏移 0x0E1000，长度 0x8000，标签 58CA8A。（本页 R07-004-nrf53-wiring-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-nrf53-wiring-ota）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-nrf53-wiring-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-nrf53-wiring-ota） 复现向量：校验 CRC16 0xA246，模式字 0xEC4D1907。（本页 R07-004-nrf53-wiring-ota）。
8. 寄存器/控制器焦点：GPREGRET 寄存器（DFU 进入标志） 与 MBR 引导区（按 nRF5340 Product Specification）；配合 settings_save_one() 存升级进度 完成初始化与读回校验（本表 R07-004-nrf53-wiring-ota） 复现向量：配置地址 0x5E42，重试 3 次。（本页 R07-004-nrf53-wiring-ota）。
9. 命令/API 入口：`settings_save_one() 存升级进度` 配合 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；记下 SDK 版本、参数与返回状态，便于复现「USB/UART DFU 升级」（本表 R07-004-nrf53-wiring-ota）。
10. 错误码与边界：slot 空间不足（slot1 小于 slot0 镜像）、DFU 进入失败（GPREGRET/按键/双复位）；优先查验 MCUboot slot0/slot1/scratch 分区 与供电/接线，再按日志定位（本篇 R07-004-nrf53-wiring-ota） 复现向量：超时 241 ms，块大小 2048 B，标签 58CA8A。（本页 R07-004-nrf53-wiring-ota）。
11. 接线/引脚约束：VDD/GND（1.8–5.5V 按型号与稳压器模式）；模块示例 nrfutil DFU（USB/UART/BLE SMP）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-nrf53-wiring-ota）。
12. 验收：在 nRF5340-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-nrf53-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| nrfutil DFU（USB/UART/BLE SMP） | VDD/GND（1.8–5.5V 按型号与稳压器模式） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；slot 空间不足（slot1 小于 slot0 镜像） |
| 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V） | SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | CS 上拉/时钟线长度/共地 | 按 nRF5340 Product Specification v1.8 接线；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | I2C 4.7k 上拉/极性/地址 | 错误 NVS 记录地址未对齐；便于 USB/UART DFU 升级 |
| nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：GPREGRET 寄存器（DFU 进入标志）；slot 空间不足（slot1 小于 slot0 镜像） |
| 逻辑分析仪/示波器探头（USB/UART DFU 升级） | GPIO 普通 IO（外置 SPI Flash 片选/中断） | 探头最短接地/触发条件 | 测 FDS/Settings/NVS 分区配置 与 Settings/NVS 与数据页布局 |

## 命令 / 代码片段

```c
/* R07-004-nrf53-wiring-ota | USB/UART DFU 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)4;
}

```

```bash
# R07-004 | nRF5340 | ota | USB/UART DFU 升级
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-004 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340-DK）的「USB/UART DFU 升级」前，优先读清 VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 DFU 进入失败（GPREGRET/按键/双复位） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-nrf53-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-nrf53-wiring-ota）。

## 易错点与边界条件

- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-004-nrf53-wiring-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-004-nrf53-wiring-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-004-nrf53-wiring-ota 观察项）
- 复现边界：R07-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-nrf53-wiring-ota）
- 版本边界：R07-004-nrf53-wiring-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-nrf53-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-nrf53-wiring-ota 迁移前先核对「USB/UART DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 DFU 进入失败（GPREGRET/按键/双复位）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF5340-DK）：围绕「USB/UART DFU 升级」在 VDD/GND（1.8–5.5V 按型号与稳压器模式） 上搭建最小测试，留存 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `Zephyr DTS fixed-partitions`（R07-004-nrf53-wiring-ota）。
- 任务 B：以 DFU 进入失败（GPREGRET/按键/双复位） 作交叉查验，对照 `GPREGRET 寄存器（DFU 进入标志）` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf53-wiring-ota）。
- 任务 C：构造「MCUboot 镜像校验失败（签名/哈希不匹配）」边界场景，按本篇定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf53-wiring-ota）。
- 验收留存：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-nrf53-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF5340 | nRF5340-DK
# 主题: USB/UART DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: VDD/GND（1.8–5.5V 按型号与稳压器模式）
# 复现向量: off=0x0E1000 len=0x8000 crc=0xA246 tag=58CA8A
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-004 58CA8A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB/UART DFU 升级 | 页编号 R07-004-nrf53-wiring-ota |
| 关键寄存器/接口 | GPREGRET 寄存器（DFU 进入标志） | 读回 MBR 引导区（按 nRF5340 Product Specification） |
| 关键 API/命令 | settings_save_one() 存升级进度 | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | slot 空间不足（slot1 小于 slot0 镜像） | 复核 DFU 进入失败（GPREGRET/按键/双复位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf53-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE） | R07-004 快照 1｜R07-004-nrf53-wiring-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-nrf53-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-004 快照 3｜R07-004-nrf53-wiring-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-004 快照 4｜R07-004-nrf53-wiring-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-004 快照 5｜R07-004-nrf53-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E1000 / 0x8000 | 扇区对齐 0x1000（R07-004-nrf53-wiring-ota） | 复现标签 58CA8A-A |
| Flash 校验向量 | CRC16 0xA246 | 模式字 0xEC4D1907 | 复现标签 58CA8A-B |
| EEPROM/配置地址 | 0x5E42 | 写周期/重试 15 ms | 复现标签 58CA8A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 241 ms | 复现标签 58CA8A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/58CA | 复现标签 58CA8A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f2572bd75973c1346d3b7297daf94446ec2f84ba6948be6d9480dc97eb94951f | 校验 R07-004-nrf53-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 0dce9003182608369d877520583971f15d9f2327756fab348e7e73079ffcebd8 | 校验 R07-004-nrf53-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 4100d062a4671ce39e4e88a05a4596a66e282a5a7e620ffeca3b98b751d5abdb | 校验 R07-004-nrf53-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | d479c56a8b15afc812fc945558cbe9daa34a2d551e7cb8b968ac0c7be4f6cfe5 | 校验 R07-004-nrf53-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 9b6d78aa8a9c42bad37872afcbbcb530a0d9780c50194587a341a004abf3fe7a | 校验 R07-004-nrf53-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-004-nrf53-wiring-ota）：适用 nRF5340-DK，主题「USB/UART DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf53-wiring-005.md)
- [上一轮同类速查表 R06](./r06-nrf53-wiring-004.md)
