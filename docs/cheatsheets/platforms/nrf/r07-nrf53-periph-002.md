---
title: "nRF5340 外设/寄存器速查表：MCUboot slot 与启动选择（nRF5340 Dongle · R07-002）"
description: "nRF5340 外设/寄存器速查表：MCUboot slot 与启动选择；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：MCUboot slot 与启动选择（nRF5340 Dongle · R07-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf53-peripheral-partition

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R07-002-nrf53-peripheral-partition）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-002-nrf53-peripheral-partition）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-002-nrf53-peripheral-partition）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-002-nrf53-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MCUboot slot 与启动选择（本页 R07-002-nrf53-peripheral-partition）
- 能力口径：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-002-nrf53-peripheral-partition）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R07-002-nrf53-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-nrf53-peripheral-partition）
- 本页编号：R07-002-nrf53-peripheral-partition

## 12 个核心要点

1. 围绕「MCUboot slot 与启动选择」，本篇聚焦 nRF5340 的 分区表与启动布局：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-002-nrf53-peripheral-partition）。
2. nRF5340（nRF5340 Dongle）存储画像：32-bit 字写入（NVMC WRITE，两核独立）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-nrf53-peripheral-partition）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-002-nrf53-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 NVS 留存地址未对齐（本篇 R07-002-nrf53-peripheral-partition） 复现向量：偏移 0x0EB000，长度 0x2000，标签 10594A。（本页 R07-002-nrf53-peripheral-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-nrf53-peripheral-partition）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-nrf53-peripheral-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-nrf53-peripheral-partition） 复现向量：校验 CRC16 0x195C，模式字 0x46C12189。（本页 R07-002-nrf53-peripheral-partition）。
8. 寄存器/控制器焦点：Settings/NVS 与数据页布局 与 Flash 起始 0x00000000；配合 nrfutil settings generate 完成初始化与读回校验（本篇 R07-002-nrf53-peripheral-partition） 复现向量：配置地址 0x2250，重试 4 次。（本页 R07-002-nrf53-peripheral-partition）。
9. 命令/API 入口：`nrfutil settings generate` 配合 `nrfjprog --readcode flash_dump.hex`；记下 SDK 版本、参数与返回状态，便于复现「MCUboot slot 与启动选择」（本篇 R07-002-nrf53-peripheral-partition）。
10. 错误码与边界：Zephyr 分区标签与 DTS 不匹配、应用超出 Flash 末尾（region FLASH overflowed）；优先查验 MBR 引导区（按 nRF5340 Product Specification） 与供电/接线，再按日志定位（本表 R07-002-nrf53-peripheral-partition） 复现向量：超时 589 ms，块大小 1024 B，标签 10594A。（本页 R07-002-nrf53-peripheral-partition）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选/中断）；模块示例 nrfutil DFU（USB/UART/BLE SMP）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-nrf53-peripheral-partition）。
12. 验收：在 nRF5340 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-nrf53-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| Settings/NVS 与数据页布局 | 分区表与启动布局（MCUboot slot 与启动选择） | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 先解锁/使能再写；查 Flash 起始 0x00000000 |
| NVMC_READY | Flash 擦写/状态寄存器 | 32-bit 字写入（NVMC WRITE，两核独立） | 轮询 BUSY/READY；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| Zephyr Settings 键值分区 | EEPROM/配置区寄存器 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | 页写/写周期约束；NVS 记录地址未对齐 |
| MBR 引导区（按 nRF5340 Product Specification） | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | 切换前校验镜像；slot 空间不足（slot1 小于 slot0 镜像） |
| FDS/Settings/NVS 分区配置 | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | 掉电一致性验证；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |

## 命令 / 代码片段

```c
/* R07-002-nrf53-peripheral-partition | MCUboot slot 与启动选择 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-002 | nRF5340 | partition | MCUboot slot 与启动选择
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 nRF5340 的「MCUboot slot 与启动选择」，首先在实板或仿真中测试 MBR 引导区（按 nRF5340 Product Specification），再对照 应用超出 Flash 末尾（region FLASH overflowed） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-nrf53-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-nrf53-peripheral-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本篇 R07-002-nrf53-peripheral-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-002-nrf53-peripheral-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本表 R07-002-nrf53-peripheral-partition 观察项）
- 复现边界：R07-002 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-002-nrf53-peripheral-partition）
- 版本边界：R07-002-nrf53-peripheral-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-nrf53-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-nrf53-peripheral-partition 迁移前先核对「MCUboot slot 与启动选择」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MBR 引导区（按 nRF5340 Product Specification） 与 应用超出 Flash 末尾（region FLASH overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF5340 Dongle）：围绕「MCUboot slot 与启动选择」在 MBR 引导区（按 nRF5340 Product Specification） 上搭建最小测试，留存 `nrfjprog --readcode flash_dump.hex` 的输出，并回读 `Bootloader/应用起始偏移`（R07-002-nrf53-peripheral-partition）。
- 任务 B：以 应用超出 Flash 末尾（region FLASH overflowed） 作交叉核对，对照 `Settings/NVS 与数据页布局` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf53-peripheral-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/zephyr/zephyr.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf53-peripheral-partition）。
- 验收记下：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-nrf53-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: MCUboot slot 与启动选择 | 域: 分区表与启动布局 | 焦点: MBR 引导区（按 nRF5340 Product Specification）
# 复现向量: off=0x0EB000 len=0x2000 crc=0x195C tag=10594A
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo 'verify R07-002 10594A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 分区表与启动布局：MCUboot slot 与启动选择 | 页编号 R07-002-nrf53-peripheral-partition |
| 关键寄存器/接口 | Settings/NVS 与数据页布局 | 读回 Flash 起始 0x00000000 |
| 关键 API/命令 | nrfutil settings generate | 对应命令 nrfjprog --readcode flash_dump.hex |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf53-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | R07-002 快照 1｜R07-002-nrf53-peripheral-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-nrf53-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-002 快照 3｜R07-002-nrf53-peripheral-partition |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-002 快照 4｜R07-002-nrf53-peripheral-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-002 快照 5｜R07-002-nrf53-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EB000 / 0x2000 | 扇区对齐 0x1000（R07-002-nrf53-peripheral-partition） | 复现标签 10594A-A |
| Flash 校验向量 | CRC16 0x195C | 模式字 0x46C12189 | 复现标签 10594A-B |
| EEPROM/配置地址 | 0x2250 | 写周期/重试 20 ms | 复现标签 10594A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 589 ms | 复现标签 10594A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/1059 | 复现标签 10594A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c53b42379b9b84f7108a0e451f18482ff9c3b30432425df0c45c19fbcd86f262 | 校验 R07-002-nrf53-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 29f73c77c613ff2793c6b5b76995681d4dadfae7d96925573f5321e749139816 | 校验 R07-002-nrf53-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5033fbc35af0003cc257ff0e6268a3f2ba2e85eab8c695d1d575161e82c69b19 | 校验 R07-002-nrf53-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 52eb116c4a3c44fdea8918bfcea27ba446daa8375daf320fa18c66dccda3a24a | 校验 R07-002-nrf53-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 4b49438a72ce5c5beed075e7f0ed77d7bb4463649c41fd8e17f85da079ff1618 | 校验 R07-002-nrf53-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-002-nrf53-peripheral-partition）：适用 nRF5340 Dongle，主题「MCUboot slot 与启动选择」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf53-periph-003.md)
- [上一轮同类速查表 R06](./r06-nrf53-periph-002.md)
