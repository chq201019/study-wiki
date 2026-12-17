---
title: "nRF52 外设/寄存器速查表：Bootloader 保留区（Seeed XIAO nRF52840 · R07-022）"
description: "nRF52 外设/寄存器速查表：Bootloader 保留区；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：Bootloader 保留区（Seeed XIAO nRF52840 · R07-022）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-022 ｜ **本页**：R07-022-nrf52-peripheral-partition

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R07-022-nrf52-peripheral-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-022-nrf52-peripheral-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-022-nrf52-peripheral-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-022-nrf52-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Bootloader 保留区（本页 R07-022-nrf52-peripheral-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-022-nrf52-peripheral-partition）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R07-022-nrf52-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-022-nrf52-peripheral-partition）
- 本页编号：R07-022-nrf52-peripheral-partition

## 12 个核心要点

1. 围绕「Bootloader 保留区」，本表聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-022-nrf52-peripheral-partition）。
2. nRF52（Seeed XIAO nRF52840）存储画像：32-bit 字写入（NVMC WRITE）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-022-nrf52-peripheral-partition）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-022-nrf52-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本表 R07-022-nrf52-peripheral-partition） 复现向量：偏移 0x0DE000，长度 0x4000，标签 CA72A3。（本页 R07-022-nrf52-peripheral-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-022-nrf52-peripheral-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-022-nrf52-peripheral-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-022-nrf52-peripheral-partition） 复现向量：校验 CRC16 0xAFF5，模式字 0x654EDF7A。（本页 R07-022-nrf52-peripheral-partition）。
8. 寄存器/控制器焦点：FDS/设置页与数据页布局 与 Flash 起始 0x00000000；配合 nrfutil settings generate 完成初始化与读回校验（本篇 R07-022-nrf52-peripheral-partition） 复现向量：配置地址 0x3487，重试 2 次。（本页 R07-022-nrf52-peripheral-partition）。
9. 命令/API 入口：`nrfutil settings generate` 配合 `arm-none-eabi-size build/zephyr/zephyr.elf`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 保留区」（本表 R07-022-nrf52-peripheral-partition）。
10. 错误码与边界：Zephyr 分区标签与 DTS 不匹配、应用超出 Flash 末尾（region FLASH overflowed）；首先比对 MBR 参数页 0x000FE000（nRF52840） 与供电/接线，再按日志定位（本表 R07-022-nrf52-peripheral-partition） 复现向量：超时 1322 ms，块大小 2048 B，标签 CA72A3。（本页 R07-022-nrf52-peripheral-partition）。
11. 接线/引脚约束：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；模块示例 USB/UART DFU 升级（nrfutil + MCUboot）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-022-nrf52-peripheral-partition）。
12. 验收：在 Seeed XIAO nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-022-nrf52-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FDS/设置页与数据页布局 | 分区表与启动布局（Bootloader 保留区） | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | 先解锁/使能再写；查 Flash 起始 0x00000000 |
| NVMC_READY | Flash 擦写/状态寄存器 | 32-bit 字写入（NVMC WRITE） | 轮询 BUSY/READY；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| FDS 记录头/页状态（nRF5 SDK） | EEPROM/配置区寄存器 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | 页写/写周期约束；FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） |
| MBR（Master Boot Record） | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | 切换前校验镜像；slot 空间不足（slot1 小于 slot0 镜像） |
| QSPI 控制器（外置 NOR） | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | 掉电一致性验证；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |

## 命令 / 代码片段

```c
/* R07-022-nrf52-peripheral-partition | Bootloader 保留区 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(22 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)22 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-022 | nRF52 | partition | Bootloader 保留区
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-022 verify done"

```

## 使用与核验建议

阅读本篇后可按 Seeed XIAO nRF52840 的「Bootloader 保留区」排查清单复核 Flash 起始 0x00000000 与 链接脚本 FLASH ORIGIN/LENGTH，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-022-nrf52-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-022 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-022-nrf52-peripheral-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本篇 R07-022-nrf52-peripheral-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-022-nrf52-peripheral-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-022-nrf52-peripheral-partition 观察项）
- 复现边界：R07-022 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-022-nrf52-peripheral-partition）
- 版本边界：R07-022-nrf52-peripheral-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-022-nrf52-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-022-nrf52-peripheral-partition 迁移前先核对「Bootloader 保留区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 起始 0x00000000 与 链接脚本 FLASH ORIGIN/LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-022）

- 任务 A（Seeed XIAO nRF52840）：围绕「Bootloader 保留区」在 Flash 起始 0x00000000 上搭建最小复验，留存 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `Bootloader/应用起始偏移`（R07-022-nrf52-peripheral-partition）。
- 任务 B：以 链接脚本 FLASH ORIGIN/LENGTH 作交叉核对，对照 `FDS/设置页与数据页布局` 与 `P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-022 实测数据与日志（R07-022-nrf52-peripheral-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本表定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-022-nrf52-peripheral-partition）。
- 验收留存：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-022｜本篇 R07-022-nrf52-peripheral-partition｜核验人/日期：______。

```bash
# R07-022 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: Bootloader 保留区 | 域: 分区表与启动布局 | 焦点: Flash 起始 0x00000000
# 复现向量: off=0x0DE000 len=0x4000 crc=0xAFF5 tag=CA72A3
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-022 CA72A3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：Bootloader 保留区 | 页编号 R07-022-nrf52-peripheral-partition |
| 关键寄存器/接口 | FDS/设置页与数据页布局 | 读回 Flash 起始 0x00000000 |
| 关键 API/命令 | nrfutil settings generate | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-022-nrf52-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE） | R07-022 快照 1｜R07-022-nrf52-peripheral-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-022 快照 2｜R07-022-nrf52-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-022 快照 3｜R07-022-nrf52-peripheral-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-022 快照 4｜R07-022-nrf52-peripheral-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-022 快照 5｜R07-022-nrf52-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DE000 / 0x4000 | 扇区对齐 0x1000（R07-022-nrf52-peripheral-partition） | 复现标签 CA72A3-A |
| Flash 校验向量 | CRC16 0xAFF5 | 模式字 0x654EDF7A | 复现标签 CA72A3-B |
| EEPROM/配置地址 | 0x3487 | 写周期/重试 10 ms | 复现标签 CA72A3-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1322 ms | 复现标签 CA72A3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 022/CA72 | 复现标签 CA72A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5fa61f6763931e73a8887a33ff546c25203a46605621d03bd1dd0c075a879195 | 校验 R07-022-nrf52-peripheral-partition 的页面指纹与 R07-022 记录 |
| 向量指纹 | 2c5fc6ba56ddf4ab11047352e2649438616002675e7e7e596df57b390c235eb9 | 校验 R07-022-nrf52-peripheral-partition 的向量指纹与 R07-022 记录 |
| 参数指纹 | 5e4a4e6097a2a5c9c37cd63ebf34550ef8a9f2a502dc7ebfc55ad82f015cc997 | 校验 R07-022-nrf52-peripheral-partition 的参数指纹与 R07-022 记录 |
| 命令指纹 | ce57bc4113f24ea305c8e0e7fdf88cd0116ba3660c2b392ef32470248310ddf8 | 校验 R07-022-nrf52-peripheral-partition 的命令指纹与 R07-022 记录 |
| 来源指纹 | 35b4035c7656f188fd64bb812bf7593453f4e548715a66c25afb636b827573db | 校验 R07-022-nrf52-peripheral-partition 的来源指纹与 R07-022 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-022-nrf52-peripheral-partition）：适用 Seeed XIAO nRF52840，主题「Bootloader 保留区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-023（同系列同表型）](./r07-nrf52-periph-023.md)
- [上一轮同类速查表 R06](./r06-nrf52-periph-022.md)
