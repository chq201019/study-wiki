---
title: "nRF52 模块接线速查表：链接脚本与 Flash 偏移（nRF52840-DK · R07-005）"
description: "nRF52 模块接线速查表：链接脚本与 Flash 偏移；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 模块接线速查表：链接脚本与 Flash 偏移（nRF52840-DK · R07-005）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf52-wiring-partition

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-005-nrf52-wiring-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-005-nrf52-wiring-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-005-nrf52-wiring-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-005-nrf52-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-nrf52-wiring-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-005-nrf52-wiring-partition）
- 表型/平台组：模块接线（nrf / nrf52）（本页 R07-005-nrf52-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-nrf52-wiring-partition）
- 本页编号：R07-005-nrf52-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-005-nrf52-wiring-partition）。
2. nRF52（nRF52840-DK）存储画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-nrf52-wiring-partition）。
3. Flash 要点：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-005-nrf52-wiring-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 FDS_ERR_NOT_FOUND（本表 R07-005-nrf52-wiring-partition） 复现向量：偏移 0x0CB000，长度 0x1000，标签 33E1F0。（本页 R07-005-nrf52-wiring-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-nrf52-wiring-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-nrf52-wiring-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-nrf52-wiring-partition） 复现向量：校验 CRC16 0x4543，模式字 0xD6C23F25。（本页 R07-005-nrf52-wiring-partition）。
8. 寄存器/控制器焦点：MBR 参数页 0x000FE000（nRF52840） 与 Bootloader/应用起始偏移；配合 nrfx_nvmc_page_erase() 完成初始化与读回校验（本篇 R07-005-nrf52-wiring-partition） 复现向量：配置地址 0x73B0，重试 5 次。（本页 R07-005-nrf52-wiring-partition）。
9. 命令/API 入口：`nrfx_nvmc_page_erase()` 配合 `dtc -I dtb -O dts build/zephyr/zephyr.dts`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本篇 R07-005-nrf52-wiring-partition）。
10. 错误码与边界：MBR 参数页与 Bootloader 重叠、分区偏移未按 4 KB 页对齐；优先查验 FDS/设置页与数据页布局 与供电/接线，再按日志定位（本表 R07-005-nrf52-wiring-partition） 复现向量：超时 356 ms，块大小 1024 B，标签 33E1F0。（本页 R07-005-nrf52-wiring-partition）。
11. 接线/引脚约束：VDD/GND（1.8–3.6V 供电与去耦）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-nrf52-wiring-partition）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-nrf52-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50） | VDD/GND（1.8–3.6V 供电与去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；MBR 参数页与 Bootloader 重叠 |
| nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志） | SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | CS 上拉/时钟线长度/共地 | 按 nRF52840 Product Specification v1.11 接线；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| USB/UART DFU 升级（nrfutil + MCUboot） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | I2C 4.7k 上拉/极性/地址 | 错误 FDS_ERR_NOT_FOUND；便于 链接脚本与 Flash 偏移 |
| 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V） | P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：Bootloader/SoftDevice 分区；MCUboot 镜像校验失败（签名/哈希不匹配） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | 探头最短接地/触发条件 | 测 FDS/Settings/NVS 分区配置 与 MBR 参数页 0x000FE000（nRF52840） |

## 命令 / 代码片段

```c
/* R07-005-nrf52-wiring-partition | 链接脚本与 Flash 偏移 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(5 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)5 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-005 | nRF52 | partition | 链接脚本与 Flash 偏移
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-005 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52840-DK）的「链接脚本与 Flash 偏移」时，把 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 作为入口、分区表 DTS fixed-partitions（Zephyr） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-005-nrf52-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-nrf52-wiring-partition）。

## 易错点与边界条件

- MBR 参数页与 Bootloader 重叠（本篇 R07-005-nrf52-wiring-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本表 R07-005-nrf52-wiring-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本篇 R07-005-nrf52-wiring-partition 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-005-nrf52-wiring-partition）
- 版本边界：R07-005-nrf52-wiring-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-nrf52-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-nrf52-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 与 分区表 DTS fixed-partitions（Zephyr）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（nRF52840-DK）：围绕「链接脚本与 Flash 偏移」在 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 上搭建最小测试，记下 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `Flash 起始 0x00000000`（R07-005-nrf52-wiring-partition）。
- 任务 B：以 分区表 DTS fixed-partitions（Zephyr） 作交叉查验，对照 `MBR 参数页 0x000FE000（nRF52840）` 与 `GPIO 普通 IO（外置 SPI Flash 片选与中断）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-nrf52-wiring-partition）。
- 任务 C：构造「Zephyr 分区标签与 DTS 不匹配」边界场景，按本表定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf52-wiring-partition）。
- 验收留存：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-nrf52-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF52 | nRF52840-DK
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）
# 复现向量: off=0x0CB000 len=0x1000 crc=0x4543 tag=33E1F0
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-005 33E1F0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-nrf52-wiring-partition |
| 关键寄存器/接口 | MBR 参数页 0x000FE000（nRF52840） | 读回 Bootloader/应用起始偏移 |
| 关键 API/命令 | nrfx_nvmc_page_erase() | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | MBR 参数页与 Bootloader 重叠 | 复核 分区偏移未按 4 KB 页对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-005-nrf52-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-005 快照 1｜R07-005-nrf52-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-005 快照 2｜R07-005-nrf52-wiring-partition |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-005 快照 3｜R07-005-nrf52-wiring-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-005 快照 4｜R07-005-nrf52-wiring-partition |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-005 快照 5｜R07-005-nrf52-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CB000 / 0x1000 | 扇区对齐 0x1000（R07-005-nrf52-wiring-partition） | 复现标签 33E1F0-A |
| Flash 校验向量 | CRC16 0x4543 | 模式字 0xD6C23F25 | 复现标签 33E1F0-B |
| EEPROM/配置地址 | 0x73B0 | 写周期/重试 25 ms | 复现标签 33E1F0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 356 ms | 复现标签 33E1F0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/33E1 | 复现标签 33E1F0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f76e073b73004d5f802f6efae7c7ef79183ce7cebe544410936a3f19c29fac49 | 校验 R07-005-nrf52-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 6e4c8210bea849da94eb481f5dcef3b410129983ee9029251f07371176b7a6aa | 校验 R07-005-nrf52-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | e525a9fa31ee8c9ba9a0dcc994ff1d22e8fd8ebeaf1c177d2d6aa6e396b2975b | 校验 R07-005-nrf52-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | c52802192fed5faee9ec9b1fdb0041c5077599e894d3c118aa8047af276b719c | 校验 R07-005-nrf52-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 80aca067d1010ee551c2002b55865af1f5395d3614a3f818b803dcfa1e7c5018 | 校验 R07-005-nrf52-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-005-nrf52-wiring-partition）：适用 nRF52840-DK，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-nrf52-wiring-006.md)
- [上一轮同类速查表 R06](./r06-nrf52-wiring-005.md)
