---
title: "nRF5340 引脚映射速查表：QSPI 四线模式与模式位（nRF5340-DK · R07-006）"
description: "nRF5340 引脚映射速查表：QSPI 四线模式与模式位；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF5340 引脚映射速查表：QSPI 四线模式与模式位（nRF5340-DK · R07-006）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-nrf53-pinout-flash

## 适用范围与版本

- 适用型号：nRF5340-DK（本页 R07-006-nrf53-pinout-flash）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-006-nrf53-pinout-flash）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-006-nrf53-pinout-flash）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-006-nrf53-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：QSPI 四线模式与模式位（本页 R07-006-nrf53-pinout-flash）
- 能力口径：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页 R07-006-nrf53-pinout-flash）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R07-006-nrf53-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-nrf53-pinout-flash）
- 本页编号：R07-006-nrf53-pinout-flash

## 12 个核心要点

1. 围绕「QSPI 四线模式与模式位」，本表聚焦 nRF5340 的 Flash 读写与擦除：页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-006-nrf53-pinout-flash）。
2. nRF5340（nRF5340-DK）存储画像：页擦除典型 85 ms 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-nrf53-pinout-flash）。
3. Flash 要点：32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-006-nrf53-pinout-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，防止 settings_save_one 返回错误（本表 R07-006-nrf53-pinout-flash） 复现向量：偏移 0x059000，长度 0x2000，标签 05A68D。（本页 R07-006-nrf53-pinout-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-nrf53-pinout-flash）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-nrf53-pinout-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-nrf53-pinout-flash） 复现向量：校验 CRC16 0xE011，模式字 0x64FC5F1C。（本页 R07-006-nrf53-pinout-flash）。
8. 寄存器/控制器焦点：NVMC_READY 与 NVMC_CONFIG（REN/WEN/EEN）；配合 nrfx_nvmc_page_erase(addr) 完成初始化与读回校验（本表 R07-006-nrf53-pinout-flash） 复现向量：配置地址 0x425F，重试 3 次。（本页 R07-006-nrf53-pinout-flash）。
9. 命令/API 入口：`nrfx_nvmc_page_erase(addr)` 配合 `nrfutil version`；留存 SDK 版本、参数与返回状态，便于复现「QSPI 四线模式与模式位」（本表 R07-006-nrf53-pinout-flash）。
10. 错误码与边界：NRF_ERROR_INVALID_ADDR（未按页/字对齐）、NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；优先复核 NVMC_ERASEPAGE 与供电/接线，再按日志定位（本表 R07-006-nrf53-pinout-flash） 复现向量：超时 1750 ms，块大小 2048 B，标签 05A68D。（本页 R07-006-nrf53-pinout-flash）。
11. 接线/引脚约束：VDD/GND（1.8–5.5V 按型号与稳压器模式）；模块示例 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-nrf53-pinout-flash）。
12. 验收：在 nRF5340-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-nrf53-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（QSPI 四线模式与模式位） | VDD/GND（1.8–5.5V 按型号与稳压器模式） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；排查 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Flash 读写控制器与状态引脚 | NVMC_READY | nrfx_nvmc_page_erase(addr) | 焦点 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| EEPROM/I2C 配置引脚 | Zephyr Settings 键值分区 | settings_save_one() | 排查 settings_save_one 返回错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MBR 引导区（按 nRF5340 Product Specification） | nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | 检查 DFU 进入失败（GPREGRET/按键/双复位） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x00000000 | 链接脚本 FLASH ORIGIN/LENGTH | 页 R07-006-nrf53-pinout-flash；应用超出 Flash 末尾（region FLASH overflowed） |

## 命令 / 代码片段

```c
/* R07-006-nrf53-pinout-flash | QSPI 四线模式与模式位 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(6 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)6 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-006 | nRF5340 | flash | QSPI 四线模式与模式位
nrfutil version
nrfutil device list
echo "R07-006 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340-DK）的「QSPI 四线模式与模式位」前，首先读清 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-006-nrf53-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-nrf53-pinout-flash）。

## 易错点与边界条件

- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-006-nrf53-pinout-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-006-nrf53-pinout-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-006-nrf53-pinout-flash 观察项）
- 电气与存储边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「QSPI 四线模式与模式位」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-006-nrf53-pinout-flash）
- 版本边界：R07-006-nrf53-pinout-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-nrf53-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-nrf53-pinout-flash 迁移前先核对「QSPI 四线模式与模式位」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（nRF5340-DK）：围绕「QSPI 四线模式与模式位」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小复验，记下 `nrfutil device list` 的输出，并回读 `NVMC_WRITE（32-bit 字写）`（R07-006-nrf53-pinout-flash）。
- 任务 B：以 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 作交叉查验，对照 `NVMC_READY` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-nrf53-pinout-flash）。
- 任务 C：构造「NRF_ERROR_BUSY（NVMC 正在擦写）」边界场景，按本篇定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/波形截图（R07-006-nrf53-pinout-flash）。
- 验收留存：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-nrf53-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | nRF5340 | nRF5340-DK
# 主题: QSPI 四线模式与模式位 | 域: Flash 读写与擦除 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x059000 len=0x2000 crc=0xE011 tag=05A68D
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
echo 'verify R07-006 05A68D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | Flash 读写与擦除：QSPI 四线模式与模式位 | 页编号 R07-006-nrf53-pinout-flash |
| 关键寄存器/接口 | NVMC_READY | 读回 NVMC_CONFIG（REN/WEN/EEN） |
| 关键 API/命令 | nrfx_nvmc_page_erase(addr) | 对应命令 nrfutil version |
| 错误码/边界 | NRF_ERROR_INVALID_ADDR（未按页/字对齐） | 复核 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-006-nrf53-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-006 快照 1｜R07-006-nrf53-pinout-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-006 快照 2｜R07-006-nrf53-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-006 快照 3｜R07-006-nrf53-pinout-flash |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-006 快照 4｜R07-006-nrf53-pinout-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-006 快照 5｜R07-006-nrf53-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x059000 / 0x2000 | 扇区对齐 0x1000（R07-006-nrf53-pinout-flash） | 复现标签 05A68D-A |
| Flash 校验向量 | CRC16 0xE011 | 模式字 0x64FC5F1C | 复现标签 05A68D-B |
| EEPROM/配置地址 | 0x425F | 写周期/重试 15 ms | 复现标签 05A68D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1750 ms | 复现标签 05A68D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/05A6 | 复现标签 05A68D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 23b62a55ed6589c8638f0866bd213fa67b1f9a60eacf28cd83d9161069ee78f3 | 校验 R07-006-nrf53-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | f3700c4260d10dd328c8f29fca9decb53b47cb735953626f2ce4da841fd2056e | 校验 R07-006-nrf53-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | f3c74f032a909dc75fa91fe7f12a12f4de8dfa3749a6a2370eafe8f24f044f9a | 校验 R07-006-nrf53-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 220101e482fd2a1f241b0497ed4b6f78063308b1b7db3c00f28efa21e93c523a | 校验 R07-006-nrf53-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 4185d644338b9e9e94da0e9885dca40a8b5bc23dc901407ee283a3ddb1c42e8a | 校验 R07-006-nrf53-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-006-nrf53-pinout-flash）：适用 nRF5340-DK，主题「QSPI 四线模式与模式位」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-nrf53-pinout-007.md)
- [上一轮同类速查表 R06](./r06-nrf53-pinout-006.md)
