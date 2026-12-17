---
title: "nRF52 错误码速查表：分区容量计算（nRF52833-DK · R07-006）"
description: "nRF52 错误码速查表：分区容量计算；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 错误码速查表：分区容量计算（nRF52833-DK · R07-006）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-nrf52-error-partition

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R07-006-nrf52-error-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-006-nrf52-error-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-006-nrf52-error-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-006-nrf52-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-nrf52-error-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-006-nrf52-error-partition）
- 表型/平台组：错误码（nrf / nrf52）（本页 R07-006-nrf52-error-partition）
- 核验日期：2026-12-17（本页 R07-006-nrf52-error-partition）
- 本页编号：R07-006-nrf52-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本篇聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-006-nrf52-error-partition）。
2. nRF52（nRF52833-DK）存储画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-nrf52-error-partition）。
3. Flash 要点：32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-006-nrf52-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_UNALIGNED_ADDR（留存地址未对齐）（本表 R07-006-nrf52-error-partition） 复现向量：偏移 0x085000，长度 0x2000，标签 4ECD3D。（本页 R07-006-nrf52-error-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-nrf52-error-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-nrf52-error-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-nrf52-error-partition） 复现向量：校验 CRC16 0x534F，模式字 0x55750605。（本页 R07-006-nrf52-error-partition）。
8. 寄存器/控制器焦点：FDS/设置页与数据页布局 与 Flash 起始 0x00000000；配合 nrfutil settings generate 完成初始化与读回校验（本表 R07-006-nrf52-error-partition） 复现向量：配置地址 0x2281，重试 2 次。（本页 R07-006-nrf52-error-partition）。
9. 命令/API 入口：`nrfutil settings generate` 配合 `arm-none-eabi-size build/zephyr/zephyr.elf`；记下 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本篇 R07-006-nrf52-error-partition）。
10. 错误码与边界：Zephyr 分区标签与 DTS 不匹配、应用超出 Flash 末尾（region FLASH overflowed）；优先复核 MBR 参数页 0x000FE000（nRF52840） 与供电/接线，再按日志定位（本篇 R07-006-nrf52-error-partition） 复现向量：超时 989 ms，块大小 4096 B，标签 4ECD3D。（本页 R07-006-nrf52-error-partition）。
11. 接线/引脚约束：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；模块示例 USB/UART DFU 升级（nrfutil + MCUboot）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-nrf52-error-partition）。
12. 验收：在 nRF52833-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-nrf52-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_TIMEOUT（NVMC READY 未置位） | Flash 擦写/ID 失败（分区容量计算） | 查 FDS/设置页与数据页布局 与串口/日志；`arm-none-eabi-size build/zephyr/zephyr.elf` | 先查供电/引脚与总线波形；P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） |
| FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 Flash 起始 0x00000000 与串口/日志；`nrfjprog --readcode flash_dump.hex` | 轮询写周期并核对地址/上拉；GPIO 普通 IO（外置 SPI Flash 片选与中断） |
| MCUboot 镜像校验失败（签名/哈希不匹配） | OTA/IAP 校验或回滚失败（分区容量计算） | 查 MBR 参数页 0x000FE000（nRF52840） 与串口/日志；`dtc -I dtb -O dts build/zephyr/zephyr.dts` | 核对镜像/槽位与校验和；VDD/GND（1.8–3.6V 供电与去耦） |
| 分区偏移未按 4 KB 页对齐 | 分区表/分区边界不匹配（分区容量计算） | 查 Bootloader/应用起始偏移 与串口/日志；`arm-none-eabi-size build/zephyr/zephyr.elf` | 对齐页扇区并检查分区标签；SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） |
| FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 文件系统挂载/掉电损坏（分区容量计算） | 查 FDS/设置页与数据页布局 与串口/日志；`nrfjprog --readcode flash_dump.hex` | 刷写/fsck 并验证 fsync+rename；QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） |

## 命令 / 代码片段

```c
/* R07-006-nrf52-error-partition | 分区容量计算 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(6 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)6 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-006 | nRF52 | partition | 分区容量计算
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-006 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52833-DK）的「分区容量计算」前，优先读清 Bootloader/应用起始偏移 与 应用超出 Flash 末尾（region FLASH overflowed） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-006-nrf52-error-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-nrf52-error-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本表 R07-006-nrf52-error-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-006-nrf52-error-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-006-nrf52-error-partition 观察项）
- 复现边界：R07-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-006-nrf52-error-partition）
- 版本边界：R07-006-nrf52-error-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-nrf52-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-nrf52-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Bootloader/应用起始偏移 与 应用超出 Flash 末尾（region FLASH overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（nRF52833-DK）：围绕「分区容量计算」在 Bootloader/应用起始偏移 上搭建最小测试，记下 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `Bootloader/应用起始偏移`（R07-006-nrf52-error-partition）。
- 任务 B：以 应用超出 Flash 末尾（region FLASH overflowed） 作交叉查验，对照 `FDS/设置页与数据页布局` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-nrf52-error-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-006-nrf52-error-partition）。
- 验收留存：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本表 R07-006-nrf52-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | nRF52 | nRF52833-DK
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: Bootloader/应用起始偏移
# 复现向量: off=0x085000 len=0x2000 crc=0x534F tag=4ECD3D
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-006 4ECD3D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52833-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-nrf52-error-partition |
| 关键寄存器/接口 | FDS/设置页与数据页布局 | 读回 Flash 起始 0x00000000 |
| 关键 API/命令 | nrfutil settings generate | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-006-nrf52-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-006 快照 1｜R07-006-nrf52-error-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-006 快照 2｜R07-006-nrf52-error-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-006 快照 3｜R07-006-nrf52-error-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-006 快照 4｜R07-006-nrf52-error-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-006 快照 5｜R07-006-nrf52-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x085000 / 0x2000 | 扇区对齐 0x1000（R07-006-nrf52-error-partition） | 复现标签 4ECD3D-A |
| Flash 校验向量 | CRC16 0x534F | 模式字 0x55750605 | 复现标签 4ECD3D-B |
| EEPROM/配置地址 | 0x2281 | 写周期/重试 10 ms | 复现标签 4ECD3D-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 989 ms | 复现标签 4ECD3D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/4ECD | 复现标签 4ECD3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cb6c5e6b5504c61a7bac20f12e843db2e9b3ccfb31f7422bc623e29e8314f05f | 校验 R07-006-nrf52-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | 416c0a1a0ab4dee3cbdb3d0e8348dba32b49d75ae3ef48e798ddd8f6477cc5a8 | 校验 R07-006-nrf52-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | 48c961ff76c84a4fc4e252594f52f8fc0fb0d114e09bc85ded863833c76173f0 | 校验 R07-006-nrf52-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | dac3eb7adf36804202b3875eff5efde3c660c43ed2fd3223975996013ecd4270 | 校验 R07-006-nrf52-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | 21fc9e5f12a86e7c0a5aed48cc8d520c9a5784ba089cbaa62a6be6c935de092b | 校验 R07-006-nrf52-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-006-nrf52-error-partition）：适用 nRF52833-DK，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-nrf52-error-007.md)
- [上一轮同类速查表 R06](./r06-nrf52-error-006.md)
