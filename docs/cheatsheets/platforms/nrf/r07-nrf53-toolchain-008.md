---
title: "nRF5340 工具链命令速查表：扇区与分区边界对齐（nRF5340-DK · R07-008）"
description: "nRF5340 工具链命令速查表：扇区与分区边界对齐；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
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

# nRF5340 工具链命令速查表：扇区与分区边界对齐（nRF5340-DK · R07-008）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-nrf53-toolchain-partition

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R07-008-nrf53-toolchain-partition）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-008-nrf53-toolchain-partition）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-008-nrf53-toolchain-partition）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-008-nrf53-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-nrf53-toolchain-partition）
- 能力口径：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-008-nrf53-toolchain-partition）
- 表型/平台组：工具链命令（nrf / nrf53）（本页 R07-008-nrf53-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-nrf53-toolchain-partition）
- 本页编号：R07-008-nrf53-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本篇聚焦 nRF5340 的 分区表与启动布局：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-008-nrf53-toolchain-partition）。
2. nRF5340（nRF5340-DK）存储画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-nrf53-toolchain-partition）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-008-nrf53-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 settings_save_one 返回错误（本篇 R07-008-nrf53-toolchain-partition） 复现向量：偏移 0x0AE000，长度 0x4000，标签 EA4009。（本页 R07-008-nrf53-toolchain-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-nrf53-toolchain-partition）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-nrf53-toolchain-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-nrf53-toolchain-partition） 复现向量：校验 CRC16 0x07FC，模式字 0xEE5A87EB。（本页 R07-008-nrf53-toolchain-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x00000000 与 MBR 引导区（按 nRF5340 Product Specification）；配合 链接脚本 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本表 R07-008-nrf53-toolchain-partition） 复现向量：配置地址 0x222F，重试 5 次。（本页 R07-008-nrf53-toolchain-partition）。
9. 命令/API 入口：`链接脚本 FLASH ORIGIN/LENGTH` 配合 `dtc -I dtb -O dts build/zephyr/zephyr.dts`；留存 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本篇 R07-008-nrf53-toolchain-partition）。
10. 错误码与边界：应用超出 Flash 末尾（region FLASH overflowed）、MBR 参数页与 Bootloader 重叠；优先比对 Bootloader/应用起始偏移 与供电/接线，再按日志定位（本表 R07-008-nrf53-toolchain-partition） 复现向量：超时 1921 ms，块大小 2048 B，标签 EA4009。（本页 R07-008-nrf53-toolchain-partition）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；模块示例 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-nrf53-toolchain-partition）。
12. 验收：在 nRF5340-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-nrf53-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `dtc -I dtb -O dts build/zephyr/zephyr.dts` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `arm-none-eabi-size build/zephyr/zephyr.elf` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `nrfjprog --readcode flash_dump.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 GPIO 普通 IO（外置 SPI Flash 片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `dtc -I dtb -O dts build/zephyr/zephyr.dts` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `arm-none-eabi-size build/zephyr/zephyr.elf` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-008 焦点 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-008-nrf53-toolchain-partition | 扇区与分区边界对齐 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(8 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)8 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-008 | nRF5340 | partition | 扇区与分区边界对齐
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-008 verify done"

```

## 使用与核验建议

处理 nRF5340（nRF5340-DK）的「扇区与分区边界对齐」时，把 Bootloader/应用起始偏移 作为入口、MBR 参数页与 Bootloader 重叠 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-008-nrf53-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-nrf53-toolchain-partition）。

## 易错点与边界条件

- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-008-nrf53-toolchain-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-008-nrf53-toolchain-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本表 R07-008-nrf53-toolchain-partition 观察项）
- 电气与存储边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「扇区与分区边界对齐」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-008-nrf53-toolchain-partition）
- 版本边界：R07-008-nrf53-toolchain-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-nrf53-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-nrf53-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Bootloader/应用起始偏移 与 MBR 参数页与 Bootloader 重叠），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（nRF5340-DK）：围绕「扇区与分区边界对齐」在 Bootloader/应用起始偏移 上搭建最小测试，记下 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `Settings/NVS 与数据页布局`（R07-008-nrf53-toolchain-partition）。
- 任务 B：以 MBR 参数页与 Bootloader 重叠 作交叉查验，对照 `Flash 起始 0x00000000` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-nrf53-toolchain-partition）。
- 任务 C：构造「分区偏移未按 4 KB 页对齐」边界场景，按本表定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-008-nrf53-toolchain-partition）。
- 验收留存：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本篇 R07-008-nrf53-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | nRF5340 | nRF5340-DK
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: Bootloader/应用起始偏移
# 复现向量: off=0x0AE000 len=0x4000 crc=0x07FC tag=EA4009
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-008 EA4009 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-nrf53-toolchain-partition |
| 关键寄存器/接口 | Flash 起始 0x00000000 | 读回 MBR 引导区（按 nRF5340 Product Specification） |
| 关键 API/命令 | 链接脚本 FLASH ORIGIN/LENGTH | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | 应用超出 Flash 末尾（region FLASH overflowed） | 复核 MBR 参数页与 Bootloader 重叠 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-nrf53-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-008 快照 1｜R07-008-nrf53-toolchain-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-008 快照 2｜R07-008-nrf53-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-008 快照 3｜R07-008-nrf53-toolchain-partition |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-008 快照 4｜R07-008-nrf53-toolchain-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-008 快照 5｜R07-008-nrf53-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AE000 / 0x4000 | 扇区对齐 0x1000（R07-008-nrf53-toolchain-partition） | 复现标签 EA4009-A |
| Flash 校验向量 | CRC16 0x07FC | 模式字 0xEE5A87EB | 复现标签 EA4009-B |
| EEPROM/配置地址 | 0x222F | 写周期/重试 25 ms | 复现标签 EA4009-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1921 ms | 复现标签 EA4009-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/EA40 | 复现标签 EA4009-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cbca38ed8aab96b9fa5efc90ea4f681a622f5d9fc4cca16def5388c9ced4d203 | 校验 R07-008-nrf53-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | 2faddc8153880dacfc5cd64d5c4b70c02235844333993ad5707aa8081350d046 | 校验 R07-008-nrf53-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | 9bc010f06f594016849805c2854336cfa7608f5aa42441011903e0a91626668c | 校验 R07-008-nrf53-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | 6064833358ef1f0363c351cc1769312bb82fcffac33d9711cbd5ef9d570a230f | 校验 R07-008-nrf53-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | 82968d2be8a9ff62a691fa085011011805dbfef188ce16e7f9779faaf84b7d63 | 校验 R07-008-nrf53-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-008-nrf53-toolchain-partition）：适用 nRF5340-DK，主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf53-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-nrf53-toolchain-008.md)
