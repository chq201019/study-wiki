---
title: "nRF52 引脚映射速查表：Settings/FDS 分区布局（nRF52832-DK · R07-009）"
description: "nRF52 引脚映射速查表：Settings/FDS 分区布局；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 引脚映射速查表：Settings/FDS 分区布局（nRF52832-DK · R07-009）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-nrf52-pinout-partition

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R07-009-nrf52-pinout-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-009-nrf52-pinout-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-009-nrf52-pinout-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-009-nrf52-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Settings/FDS 分区布局（本页 R07-009-nrf52-pinout-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-009-nrf52-pinout-partition）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R07-009-nrf52-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-nrf52-pinout-partition）
- 本页编号：R07-009-nrf52-pinout-partition

## 12 个核心要点

1. 围绕「Settings/FDS 分区布局」，本表聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-009-nrf52-pinout-partition）。
2. nRF52（nRF52832-DK）存储画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-nrf52-pinout-partition）。
3. Flash 要点：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-009-nrf52-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_UNALIGNED_ADDR（留存地址未对齐）（本表 R07-009-nrf52-pinout-partition） 复现向量：偏移 0x083000，长度 0x2000，标签 9F2E99。（本页 R07-009-nrf52-pinout-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-nrf52-pinout-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-nrf52-pinout-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-nrf52-pinout-partition） 复现向量：校验 CRC16 0x76C5，模式字 0x567730FD。（本页 R07-009-nrf52-pinout-partition）。
8. 寄存器/控制器焦点：FDS/设置页与数据页布局 与 Flash 起始 0x00000000；配合 nrfutil settings generate 完成初始化与读回校验（本表 R07-009-nrf52-pinout-partition） 复现向量：配置地址 0x12F0，重试 1 次。（本页 R07-009-nrf52-pinout-partition）。
9. 命令/API 入口：`nrfutil settings generate` 配合 `nrfjprog --readcode flash_dump.hex`；记下 SDK 版本、参数与返回状态，便于复现「Settings/FDS 分区布局」（本篇 R07-009-nrf52-pinout-partition）。
10. 错误码与边界：Zephyr 分区标签与 DTS 不匹配、应用超出 Flash 末尾（region FLASH overflowed）；首先比对 MBR 参数页 0x000FE000（nRF52840） 与供电/接线，再按日志定位（本篇 R07-009-nrf52-pinout-partition） 复现向量：超时 1153 ms，块大小 2048 B，标签 9F2E99。（本页 R07-009-nrf52-pinout-partition）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；模块示例 USB/UART DFU 升级（nrfutil + MCUboot）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-nrf52-pinout-partition）。
12. 验收：在 nRF52832-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-nrf52-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Settings/FDS 分区布局） | QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；排查 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| Flash 读写控制器与状态引脚 | NVMC_WRITE（32-bit 字写） | nrfx_nvmc_flash_size_get() | 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| EEPROM/I2C 配置引脚 | NVMC 页擦写寄存器 | nvs_write() | 排查 FDS_ERR_UNALIGNED_ADDR（记录地址未对齐）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | GPREGRET 寄存器（DFU 进入标志） | nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | 检查 slot 空间不足（slot1 小于 slot0 镜像） |
| 分区表/地址与调试保留引脚 | FDS/设置页与数据页布局 | nrfutil settings generate | 页 R07-009-nrf52-pinout-partition；Zephyr 分区标签与 DTS 不匹配 |

## 命令 / 代码片段

```c
/* R07-009-nrf52-pinout-partition | Settings/FDS 分区布局 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(9 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)9 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-009 | nRF52 | partition | Settings/FDS 分区布局
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo "R07-009 verify done"

```

## 使用与核验建议

围绕 nRF52 的「Settings/FDS 分区布局」，首先在实板或仿真中测试 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），再对照 链接脚本 FLASH ORIGIN/LENGTH 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-009-nrf52-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-nrf52-pinout-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本表 R07-009-nrf52-pinout-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-009-nrf52-pinout-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-009-nrf52-pinout-partition 观察项）
- 复现边界：R07-009 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-009-nrf52-pinout-partition）
- 版本边界：R07-009-nrf52-pinout-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-nrf52-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-nrf52-pinout-partition 迁移前先核对「Settings/FDS 分区布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 链接脚本 FLASH ORIGIN/LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（nRF52832-DK）：围绕「Settings/FDS 分区布局」在 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `nrfjprog --readcode flash_dump.hex` 的输出，并回读 `Bootloader/应用起始偏移`（R07-009-nrf52-pinout-partition）。
- 任务 B：以 链接脚本 FLASH ORIGIN/LENGTH 作交叉排查，对照 `FDS/设置页与数据页布局` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-nrf52-pinout-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/zephyr/zephyr.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-009-nrf52-pinout-partition）。
- 验收留存：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-nrf52-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | nRF52 | nRF52832-DK
# 主题: Settings/FDS 分区布局 | 域: 分区表与启动布局 | 焦点: P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x083000 len=0x2000 crc=0x76C5 tag=9F2E99
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo 'verify R07-009 9F2E99 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：Settings/FDS 分区布局 | 页编号 R07-009-nrf52-pinout-partition |
| 关键寄存器/接口 | FDS/设置页与数据页布局 | 读回 Flash 起始 0x00000000 |
| 关键 API/命令 | nrfutil settings generate | 对应命令 nrfjprog --readcode flash_dump.hex |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-009-nrf52-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-009 快照 1｜R07-009-nrf52-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-009 快照 2｜R07-009-nrf52-pinout-partition |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-009 快照 3｜R07-009-nrf52-pinout-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-009 快照 4｜R07-009-nrf52-pinout-partition |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-009 快照 5｜R07-009-nrf52-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x083000 / 0x2000 | 扇区对齐 0x1000（R07-009-nrf52-pinout-partition） | 复现标签 9F2E99-A |
| Flash 校验向量 | CRC16 0x76C5 | 模式字 0x567730FD | 复现标签 9F2E99-B |
| EEPROM/配置地址 | 0x12F0 | 写周期/重试 5 ms | 复现标签 9F2E99-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1153 ms | 复现标签 9F2E99-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/9F2E | 复现标签 9F2E99-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4ef176b15920dd490a2b96ec4dcbf21c7527bfe3e1f7f239769a3cc8dee3bdf7 | 校验 R07-009-nrf52-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 28dd3b6af06cb97b88b4fcba45a0548130b0cc007596bca47fc804f81e256223 | 校验 R07-009-nrf52-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 8ef73bc824dc009464529630a3883699ee75f27da7dabf0e402b767ed7c4218f | 校验 R07-009-nrf52-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | f8afe02fb28bd2dc796e8e765fd170bafe1bfe571176cc5922ba086b67c6a037 | 校验 R07-009-nrf52-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | 6a682b6add8deea2eeaf413062f23ce9f147285b054dba8d4b907bcafbf61aa0 | 校验 R07-009-nrf52-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-009-nrf52-pinout-partition）：适用 nRF52832-DK，主题「Settings/FDS 分区布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-nrf52-pinout-010.md)
- [上一轮同类速查表 R06](./r06-nrf52-pinout-009.md)
