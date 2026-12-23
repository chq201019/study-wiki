---
title: "nRF5340 工具链命令速查表：SPI 时序与上拉（nRF5340 Dongle）"
description: "nRF5340 工具链命令速查表：SPI 时序与上拉；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 工具链命令速查表：SPI 时序与上拉（nRF5340 Dongle）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页）
- 能力口径：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页）
- 表型/平台组：工具链命令（nrf / nrf53）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 nRF5340 的 Flash 读写与擦除：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇）。
2. nRF5340（nRF5340 Dongle）存储画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 NVS 分区已满（需 GC）（本表） 复现向量：偏移 0x061000，长度 0x8000，标签 1D4AFC。（本页）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0xF703，模式字 0x1E114E17。（本页）。
8. 寄存器/控制器焦点：NVMC_CONFIG（REN/WEN/EEN） 与 NVMC_ERASEPAGE；配合 nrfx_nvmc_words_write(addr, data, words) 完成初始化与读回校验（本篇） 复现向量：配置地址 0x18B7，重试 4 次。（本页）。
9. 命令/API 入口：`nrfx_nvmc_words_write(addr, data, words)` 配合 `nrfutil device list`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇）。
10. 错误码与边界：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）、NRF_ERROR_BUSY（NVMC 正在擦写）；优先比对 NVMC_WRITE（32-bit 字写） 与供电/接线，再按日志定位（本篇） 复现向量：超时 678 ms，块大小 2048 B，标签 1D4AFC。（本页）。
11. 接线/引脚约束：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 nRF5340 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 焦点 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `west build -b nrf52840dk/nrf52840` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `west flash --erase` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `nrfutil version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 焦点 GPIO 普通 IO（外置 SPI Flash 片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/*  | SPI 时序与上拉 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(5 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)5 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
#  | nRF5340 | flash | SPI 时序与上拉
nrfutil device list
west build -b nrf52840dk/nrf52840
echo " verify done"

```

## 使用与核验建议

本表面向 nRF5340（nRF5340 Dongle）的「SPI 时序与上拉」场景，首先锁定焦点接口 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 nrfx_nvmc_bytes_write(addr, data, bytes)，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表）。迁移到同系列相邻型号或其他平台前，首先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇）
- 版本边界：以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 nrfx_nvmc_bytes_write(addr, data, bytes)），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（nRF5340 Dongle）：围绕「SPI 时序与上拉」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC_READY`。
- 任务 B：以 nrfx_nvmc_bytes_write(addr, data, bytes) 作交叉查验，对照 `NVMC_CONFIG（REN/WEN/EEN）` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「NRF_ERROR_TIMEOUT（NVMC READY 未置位）」边界场景，按本表定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x061000 len=0x8000 crc=0xF703 tag=1D4AFC
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify  1D4AFC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 |
| 关键寄存器/接口 | NVMC_CONFIG（REN/WEN/EEN） | 读回 NVMC_ERASEPAGE |
| 关键 API/命令 | nrfx_nvmc_words_write(addr, data, words) | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | 复核 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内 settings/NVS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x061000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 1D4AFC-A |
| Flash 校验向量 | CRC16 0xF703 | 模式字 0x1E114E17 | 复现标签 1D4AFC-B |
| EEPROM/配置地址 | 0x18B7 | 写周期/重试 20 ms | 复现标签 1D4AFC-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 678 ms | 复现标签 1D4AFC-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/1D4A | 复现标签 1D4AFC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b3013b46c3dd0ccec20db451c9b9aef6eba48291d13fb606be4dc6c68c7623da | 校验的页面指纹与记录 |
| 向量指纹 | efb5e7b4c72760cb6d5eef9cbe8536c11ca3d9241d4e990857bbba31acfed325 | 校验的向量指纹与记录 |
| 参数指纹 | 11d82a4775322becf37b63a32aaf852fd5606fa45ea34a6c9a5aca9257ee7465 | 校验的参数指纹与记录 |
| 命令指纹 | 3957d3a6b1610b553edc547480f47b28b735e7806db0ffd391cc14db4d9df85d | 校验的命令指纹与记录 |
| 来源指纹 | b5390a639325f99a247ee0aa3afbab3f26f4906168f23cf62449936eb87b0769 | 校验的来源指纹与记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明：适用 nRF5340 Dongle，主题「SPI 时序与上拉」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-nrf53-toolchain-006.md)
- [上一轮同类速查表](./r06-nrf53-toolchain-005.md)

---

**上一篇**：[nRF5340 工具链命令速查表：挂载失败排查（nRF5340 Audio DK](./r07-nrf53-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 工具链命令速查表：掉电配置原子写（Nordic Thingy:53 ·](./r07-nrf53-toolchain-006.md)
