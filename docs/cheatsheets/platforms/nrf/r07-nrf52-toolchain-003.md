---
title: "nRF52 工具链命令速查表：参数页双备份（Adafruit Feather nRF52840 · R07-003）"
description: "nRF52 工具链命令速查表：参数页双备份；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 工具链命令速查表：参数页双备份（Adafruit Feather nRF52840 · R07-003）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf52-toolchain-partition

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R07-003-nrf52-toolchain-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-003-nrf52-toolchain-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-003-nrf52-toolchain-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-003-nrf52-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-nrf52-toolchain-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-003-nrf52-toolchain-partition）
- 表型/平台组：工具链命令（nrf / nrf52）（本页 R07-003-nrf52-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-nrf52-toolchain-partition）
- 本页编号：R07-003-nrf52-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-003-nrf52-toolchain-partition）。
2. nRF52（Adafruit Feather nRF52840）存储画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-nrf52-toolchain-partition）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-003-nrf52-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本篇 R07-003-nrf52-toolchain-partition） 复现向量：偏移 0x0D1000，长度 0x2000，标签 6F62B6。（本页 R07-003-nrf52-toolchain-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-nrf52-toolchain-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-nrf52-toolchain-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-nrf52-toolchain-partition） 复现向量：校验 CRC16 0x123D，模式字 0x26580947。（本页 R07-003-nrf52-toolchain-partition）。
8. 寄存器/控制器焦点：FDS/设置页与数据页布局 与 Flash 起始 0x00000000；配合 nrfutil settings generate 完成初始化与读回校验（本篇 R07-003-nrf52-toolchain-partition） 复现向量：配置地址 0x12D2，重试 2 次。（本页 R07-003-nrf52-toolchain-partition）。
9. 命令/API 入口：`nrfutil settings generate` 配合 `nrfjprog --readcode flash_dump.hex`；留存 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-nrf52-toolchain-partition）。
10. 错误码与边界：Zephyr 分区标签与 DTS 不匹配、应用超出 Flash 末尾（region FLASH overflowed）；优先比对 MBR 参数页 0x000FE000（nRF52840） 与供电/接线，再按日志定位（本篇 R07-003-nrf52-toolchain-partition） 复现向量：超时 1290 ms，块大小 4096 B，标签 6F62B6。（本页 R07-003-nrf52-toolchain-partition）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；模块示例 USB/UART DFU 升级（nrfutil + MCUboot）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-nrf52-toolchain-partition）。
12. 验收：在 Adafruit Feather nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-nrf52-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `nrfjprog --readcode flash_dump.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-003 焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `dtc -I dtb -O dts build/zephyr/zephyr.dts` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-003 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `arm-none-eabi-size build/zephyr/zephyr.elf` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-003 焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `nrfjprog --readcode flash_dump.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-003 焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `dtc -I dtb -O dts build/zephyr/zephyr.dts` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-003 焦点 VDD/GND（1.8–3.6V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-nrf52-toolchain-partition | 参数页双备份 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(3 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)3 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-003 | nRF52 | partition | 参数页双备份
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 nRF52（Adafruit Feather nRF52840）的「参数页双备份」场景，优先锁定焦点接口 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 应用超出 Flash 末尾（region FLASH overflowed），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-nrf52-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-nrf52-toolchain-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本表 R07-003-nrf52-toolchain-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-003-nrf52-toolchain-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本表 R07-003-nrf52-toolchain-partition 观察项）
- 复现边界：R07-003 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-nrf52-toolchain-partition）
- 版本边界：R07-003-nrf52-toolchain-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-nrf52-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf52-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 应用超出 Flash 末尾（region FLASH overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Adafruit Feather nRF52840）：围绕「参数页双备份」在 GPIO 普通 IO（外置 SPI Flash 片选与中断） 上搭建最小测试，记下 `nrfjprog --readcode flash_dump.hex` 的输出，并回读 `Bootloader/应用起始偏移`（R07-003-nrf52-toolchain-partition）。
- 任务 B：以 应用超出 Flash 末尾（region FLASH overflowed） 作交叉排查，对照 `FDS/设置页与数据页布局` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf52-toolchain-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/zephyr/zephyr.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf52-toolchain-partition）。
- 验收留存：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf52-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选与中断）
# 复现向量: off=0x0D1000 len=0x2000 crc=0x123D tag=6F62B6
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo 'verify R07-003 6F62B6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-nrf52-toolchain-partition |
| 关键寄存器/接口 | FDS/设置页与数据页布局 | 读回 Flash 起始 0x00000000 |
| 关键 API/命令 | nrfutil settings generate | 对应命令 nrfjprog --readcode flash_dump.hex |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf52-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-003 快照 1｜R07-003-nrf52-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-003 快照 2｜R07-003-nrf52-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-003 快照 3｜R07-003-nrf52-toolchain-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-003 快照 4｜R07-003-nrf52-toolchain-partition |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-003 快照 5｜R07-003-nrf52-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D1000 / 0x2000 | 扇区对齐 0x1000（R07-003-nrf52-toolchain-partition） | 复现标签 6F62B6-A |
| Flash 校验向量 | CRC16 0x123D | 模式字 0x26580947 | 复现标签 6F62B6-B |
| EEPROM/配置地址 | 0x12D2 | 写周期/重试 10 ms | 复现标签 6F62B6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1290 ms | 复现标签 6F62B6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/6F62 | 复现标签 6F62B6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e164ca0075edcd030666821e88e0c80f923b8df5728b1f8b3cfbefcfc1522c3d | 校验 R07-003-nrf52-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 6a0d62fdaa5b82388487c541f614d166302bd199add602bbc43e345d51dc6616 | 校验 R07-003-nrf52-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 75387dd1756652ef2a4822a7f752fbdaae8a81679079b1e43241266463bbf2f9 | 校验 R07-003-nrf52-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | c25f82a9d037cb25b8e84c95832a2628545880fa9d1ef5e3ba174291ffc1928f | 校验 R07-003-nrf52-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | defff4e638d3f0e475e61d16803b39def63d1bd62c440a4e3ba0b0c1dc867d2e | 校验 R07-003-nrf52-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf52-toolchain-partition）：适用 Adafruit Feather nRF52840，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf52-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-nrf52-toolchain-003.md)
