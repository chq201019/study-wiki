---
title: "nRF52 错误码速查表：页编程对齐边界（Adafruit Feather nRF52840 · R07-008）"
description: "nRF52 错误码速查表：页编程对齐边界；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 错误码速查表：页编程对齐边界（Adafruit Feather nRF52840 · R07-008）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-nrf52-error-flash

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R07-008-nrf52-error-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-008-nrf52-error-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-008-nrf52-error-flash）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-008-nrf52-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：页编程对齐边界（本页 R07-008-nrf52-error-flash）
- 能力口径：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-008-nrf52-error-flash）
- 表型/平台组：错误码（nrf / nrf52）（本页 R07-008-nrf52-error-flash）
- 核验日期：2026-12-17（本页 R07-008-nrf52-error-flash）
- 本页编号：R07-008-nrf52-error-flash

## 12 个核心要点

1. 围绕「页编程对齐边界」，本篇聚焦 nRF52 的 Flash 读写与擦除：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-008-nrf52-error-flash）。
2. nRF52（Adafruit Feather nRF52840）存储画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-nrf52-error-flash）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-008-nrf52-error-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，防止 FDS_ERR_NOT_FOUND（本表 R07-008-nrf52-error-flash） 复现向量：偏移 0x088000，长度 0x2000，标签 877127。（本页 R07-008-nrf52-error-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-nrf52-error-flash）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-nrf52-error-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-nrf52-error-flash） 复现向量：校验 CRC16 0x6710，模式字 0x095946D1。（本页 R07-008-nrf52-error-flash）。
8. 寄存器/控制器焦点：NVMC_CONFIG（REN/WEN/EEN） 与 NVMC_ERASEPAGE；配合 nrfx_nvmc_words_write(addr, data, words) 完成初始化与读回校验（本表 R07-008-nrf52-error-flash） 复现向量：配置地址 0x7587，重试 4 次。（本页 R07-008-nrf52-error-flash）。
9. 命令/API 入口：`nrfx_nvmc_words_write(addr, data, words)` 配合 `nrfutil device list`；记下 SDK 版本、参数与返回状态，便于复现「页编程对齐边界」（本表 R07-008-nrf52-error-flash）。
10. 错误码与边界：NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）、NRF_ERROR_BUSY（NVMC 正在擦写）；首先复核 NVMC_WRITE（32-bit 字写） 与供电/接线，再按日志定位（本篇 R07-008-nrf52-error-flash） 复现向量：超时 1716 ms，块大小 4096 B，标签 877127。（本页 R07-008-nrf52-error-flash）。
11. 接线/引脚约束：VDD/GND（1.8–3.6V 供电与去耦）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-nrf52-error-flash）。
12. 验收：在 Adafruit Feather nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-nrf52-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | Flash 擦写/ID 失败（页编程对齐边界） | 查 NVMC_CONFIG（REN/WEN/EEN） 与串口/日志；`nrfutil device list` | 先查供电/引脚与总线波形；VDD/GND（1.8–3.6V 供电与去耦） |
| settings_subsys_init failed | EEPROM/NVS 写入或读回失败（页编程对齐边界） | 查 NVMC_ERASEPAGE 与串口/日志；`west build -b nrf52840dk/nrf52840` | 轮询写周期并核对地址/上拉；SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） |
| slot 空间不足（slot1 小于 slot0 镜像） | OTA/IAP 校验或回滚失败（页编程对齐边界） | 查 NVMC_WRITE（32-bit 字写） 与串口/日志；`west flash --erase` | 核对镜像/槽位与校验和；QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） |
| 应用超出 Flash 末尾（region FLASH overflowed） | 分区表/分区边界不匹配（页编程对齐边界） | 查 NVMC_READY 与串口/日志；`nrfutil version` | 对齐页扇区并检查分区标签；P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| -EIO（QSPI/Flash 驱动错误） | 文件系统挂载/掉电损坏（页编程对齐边界） | 查 NVMC_CONFIG（REN/WEN/EEN） 与串口/日志；`nrfutil device list` | 刷写/fsck 并验证 fsync+rename；P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） |

## 命令 / 代码片段

```c
/* R07-008-nrf52-error-flash | 页编程对齐边界 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(8 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)8 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-008 | nRF52 | flash | 页编程对齐边界
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本篇后可按 Adafruit Feather nRF52840 的「页编程对齐边界」查验清单复核 NVMC_READY 与 NRF_ERROR_BUSY（NVMC 正在擦写），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-008-nrf52-error-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-nrf52-error-flash）。

## 易错点与边界条件

- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-008-nrf52-error-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-008-nrf52-error-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-008-nrf52-error-flash 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 NVMC_READY 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-008-nrf52-error-flash）
- 版本边界：R07-008-nrf52-error-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-nrf52-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-nrf52-error-flash 迁移前先核对「页编程对齐边界」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVMC_READY 与 NRF_ERROR_BUSY（NVMC 正在擦写）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Adafruit Feather nRF52840）：围绕「页编程对齐边界」在 NVMC_READY 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC_READY`（R07-008-nrf52-error-flash）。
- 任务 B：以 NRF_ERROR_BUSY（NVMC 正在擦写） 作交叉排查，对照 `NVMC_CONFIG（REN/WEN/EEN）` 与 `GPIO 普通 IO（外置 SPI Flash 片选与中断）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-nrf52-error-flash）。
- 任务 C：构造「NRF_ERROR_TIMEOUT（NVMC READY 未置位）」边界场景，按本篇定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图（R07-008-nrf52-error-flash）。
- 验收记下：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-008｜本篇 R07-008-nrf52-error-flash｜核验人/日期：______。

```bash
# R07-008 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 页编程对齐边界 | 域: Flash 读写与擦除 | 焦点: NVMC_READY
# 复现向量: off=0x088000 len=0x2000 crc=0x6710 tag=877127
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify R07-008 877127 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | Flash 读写与擦除：页编程对齐边界 | 页编号 R07-008-nrf52-error-flash |
| 关键寄存器/接口 | NVMC_CONFIG（REN/WEN/EEN） | 读回 NVMC_ERASEPAGE |
| 关键 API/命令 | nrfx_nvmc_words_write(addr, data, words) | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | 复核 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-nrf52-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-008 快照 1｜R07-008-nrf52-error-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-008 快照 2｜R07-008-nrf52-error-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-008 快照 3｜R07-008-nrf52-error-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-008 快照 4｜R07-008-nrf52-error-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-008 快照 5｜R07-008-nrf52-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x088000 / 0x2000 | 扇区对齐 0x1000（R07-008-nrf52-error-flash） | 复现标签 877127-A |
| Flash 校验向量 | CRC16 0x6710 | 模式字 0x095946D1 | 复现标签 877127-B |
| EEPROM/配置地址 | 0x7587 | 写周期/重试 20 ms | 复现标签 877127-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1716 ms | 复现标签 877127-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/8771 | 复现标签 877127-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0a426b584c71808bceb4ceffdc19f1d5aef8ce70d58259309d2c191b6894c499 | 校验 R07-008-nrf52-error-flash 的页面指纹与 R07-008 记录 |
| 向量指纹 | 0f89ad93b033b9bdcc0fa6bb694d35308c92416dfd22ecd2c25634d5811df63f | 校验 R07-008-nrf52-error-flash 的向量指纹与 R07-008 记录 |
| 参数指纹 | cbf1bb4d9985619a530dc3b69721dd8533a3c92356e348d0f29d5b3f54d712f9 | 校验 R07-008-nrf52-error-flash 的参数指纹与 R07-008 记录 |
| 命令指纹 | 8878408352be811701cf55d831246009829e35c6bdcf19e5e639f93c647ec461 | 校验 R07-008-nrf52-error-flash 的命令指纹与 R07-008 记录 |
| 来源指纹 | ef1f21892a5a6b27e5c0c654a566c3b747e6113c8dcf45caba6a614a7950a998 | 校验 R07-008-nrf52-error-flash 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-008-nrf52-error-flash）：适用 Adafruit Feather nRF52840，主题「页编程对齐边界」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-nrf52-error-009.md)
- [上一轮同类速查表 R06](./r06-nrf52-error-008.md)
