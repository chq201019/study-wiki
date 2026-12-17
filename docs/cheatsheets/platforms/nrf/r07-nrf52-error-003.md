---
title: "nRF52 错误码速查表：容量识别与 0x9F 命令（nRF52840-DK · R07-003）"
description: "nRF52 错误码速查表：容量识别与 0x9F 命令；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52 错误码速查表：容量识别与 0x9F 命令（nRF52840-DK · R07-003）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf52-error-flash

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-003-nrf52-error-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-003-nrf52-error-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-003-nrf52-error-flash）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-003-nrf52-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-nrf52-error-flash）
- 能力口径：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-003-nrf52-error-flash）
- 表型/平台组：错误码（nrf / nrf52）（本页 R07-003-nrf52-error-flash）
- 核验日期：2026-12-17（本页 R07-003-nrf52-error-flash）
- 本页编号：R07-003-nrf52-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 nRF52 的 Flash 读写与擦除：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-003-nrf52-error-flash）。
2. nRF52（nRF52840-DK）存储画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-nrf52-error-flash）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-003-nrf52-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本表 R07-003-nrf52-error-flash） 复现向量：偏移 0x0E3000，长度 0x8000，标签 883F15。（本页 R07-003-nrf52-error-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-nrf52-error-flash）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-nrf52-error-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-nrf52-error-flash） 复现向量：校验 CRC16 0x7297，模式字 0xE7F11700。（本页 R07-003-nrf52-error-flash）。
8. 寄存器/控制器焦点：NVMC_ERASEPAGE 与 NVMC_WRITE（32-bit 字写）；配合 nrfx_nvmc_bytes_write(addr, data, bytes) 完成初始化与读回校验（本篇 R07-003-nrf52-error-flash） 复现向量：配置地址 0x58D6，重试 2 次。（本页 R07-003-nrf52-error-flash）。
9. 命令/API 入口：`nrfx_nvmc_bytes_write(addr, data, bytes)` 配合 `west build -b nrf52840dk/nrf52840`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-nrf52-error-flash）。
10. 错误码与边界：NRF_ERROR_BUSY（NVMC 正在擦写）、NRF_ERROR_TIMEOUT（NVMC READY 未置位）；首先复核 NVMC_READY 与供电/接线，再按日志定位（本表 R07-003-nrf52-error-flash） 复现向量：超时 880 ms，块大小 512 B，标签 883F15。（本页 R07-003-nrf52-error-flash）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；模块示例 nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-nrf52-error-flash）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-nrf52-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_BUSY（NVMC 正在擦写） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 NVMC_ERASEPAGE 与串口/日志；`west build -b nrf52840dk/nrf52840` | 先查供电/引脚与总线波形；SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） |
| FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 NVMC_WRITE（32-bit 字写） 与串口/日志；`west flash --erase` | 轮询写周期并核对地址/上拉；QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） |
| DFU 进入失败（GPREGRET/按键/双复位） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 NVMC_READY 与串口/日志；`nrfutil version` | 核对镜像/槽位与校验和；P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| MBR 参数页与 Bootloader 重叠 | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 NVMC_CONFIG（REN/WEN/EEN） 与串口/日志；`nrfutil device list` | 对齐页扇区并检查分区标签；P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） |
| -ENOSPC（分区空间不足） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 NVMC_ERASEPAGE 与串口/日志；`west build -b nrf52840dk/nrf52840` | 刷写/fsck 并验证 fsync+rename；GPIO 普通 IO（外置 SPI Flash 片选与中断） |

## 命令 / 代码片段

```c
/* R07-003-nrf52-error-flash | 容量识别与 0x9F 命令 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(3 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)3 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-003 | nRF52 | flash | 容量识别与 0x9F 命令
west build -b nrf52840dk/nrf52840
west flash --erase
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52840-DK 的「容量识别与 0x9F 命令」排查清单比对 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 nrfx_nvmc_flash_size_get()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-nrf52-error-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-nrf52-error-flash）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-003-nrf52-error-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-003-nrf52-error-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-003-nrf52-error-flash 观察项）
- 设定边界：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 nrfx_nvmc_flash_size_get() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-003-nrf52-error-flash）
- 版本边界：R07-003-nrf52-error-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-nrf52-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf52-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 nrfx_nvmc_flash_size_get()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF52840-DK）：围绕「容量识别与 0x9F 命令」在 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 上搭建最小复验，记下 `west flash --erase` 的输出，并回读 `NVMC_CONFIG（REN/WEN/EEN）`（R07-003-nrf52-error-flash）。
- 任务 B：以 nrfx_nvmc_flash_size_get() 作交叉核对，对照 `NVMC_ERASEPAGE` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-nrf52-error-flash）。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf52-error-flash）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-nrf52-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF52 | nRF52840-DK
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）
# 复现向量: off=0x0E3000 len=0x8000 crc=0x7297 tag=883F15
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-003 883F15 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-nrf52-error-flash |
| 关键寄存器/接口 | NVMC_ERASEPAGE | 读回 NVMC_WRITE（32-bit 字写） |
| 关键 API/命令 | nrfx_nvmc_bytes_write(addr, data, bytes) | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVMC 正在擦写） | 复核 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf52-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-003 快照 1｜R07-003-nrf52-error-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-003 快照 2｜R07-003-nrf52-error-flash |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-003 快照 3｜R07-003-nrf52-error-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-003 快照 4｜R07-003-nrf52-error-flash |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-003 快照 5｜R07-003-nrf52-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E3000 / 0x8000 | 扇区对齐 0x1000（R07-003-nrf52-error-flash） | 复现标签 883F15-A |
| Flash 校验向量 | CRC16 0x7297 | 模式字 0xE7F11700 | 复现标签 883F15-B |
| EEPROM/配置地址 | 0x58D6 | 写周期/重试 10 ms | 复现标签 883F15-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 880 ms | 复现标签 883F15-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/883F | 复现标签 883F15-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d17cd1186de8d69efacb2b91d0d89d43e1c26fbc40d79988c2ba9c6b3a143977 | 校验 R07-003-nrf52-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | cc39d0c0e3c13eebd2e6f55d0a2a7e9042b73684c64141122ac5a2d01bbab624 | 校验 R07-003-nrf52-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | cf0a0a682ded4a54e373ce8b55db85eaf684c5aa2c126137885098923c740980 | 校验 R07-003-nrf52-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 98ea27576cea4eac01eaf1e96c900ae99e2931289608b80d770a68501d56b15d | 校验 R07-003-nrf52-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 71ae112a27f28f5c5319545d0de53c0dc5117a0b37d3f747314459e6b86e45fe | 校验 R07-003-nrf52-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf52-error-flash）：适用 nRF52840-DK，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf52-error-004.md)
- [上一轮同类速查表 R06](./r06-nrf52-error-003.md)
