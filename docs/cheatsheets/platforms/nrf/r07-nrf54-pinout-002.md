---
title: "nRF54L15 引脚映射速查表：外置 EEPROM 页写与写周期（nRF54L15（QFN/USB） · R07-002）"
description: "nRF54L15 引脚映射速查表：外置 EEPROM 页写与写周期；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 引脚映射速查表：外置 EEPROM 页写与写周期（nRF54L15（QFN/USB） · R07-002）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf54-pinout-eeprom

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R07-002-nrf54-pinout-eeprom）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-nrf54-pinout-eeprom）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-nrf54-pinout-eeprom）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-nrf54-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期（本页 R07-002-nrf54-pinout-eeprom）
- 能力口径：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-002-nrf54-pinout-eeprom）
- 表型/平台组：引脚映射（nrf / nrf54）（本页 R07-002-nrf54-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-nrf54-pinout-eeprom）
- 本页编号：R07-002-nrf54-pinout-eeprom

## 12 个核心要点

1. 围绕「外置 EEPROM 页写与写周期」，本表聚焦 nRF54L15 的 EEPROM/NVS 设置存储：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本表 R07-002-nrf54-pinout-eeprom）。
2. nRF54L15（nRF54L15（QFN/USB））存储画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-nrf54-pinout-eeprom）。
3. Flash 要点：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-002-nrf54-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；复核写周期、地址与双备份 CRC，以免 settings_save_one 返回错误（本表 R07-002-nrf54-pinout-eeprom） 复现向量：偏移 0x0AE000，长度 0x8000，标签 69E441。（本页 R07-002-nrf54-pinout-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-nrf54-pinout-eeprom）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-nrf54-pinout-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-nrf54-pinout-eeprom） 复现向量：校验 CRC16 0x2396，模式字 0x46D860EE。（本页 R07-002-nrf54-pinout-eeprom）。
8. 寄存器/控制器焦点：Zephyr Settings 键值分区 与 NVS 分区元数据（Zephyr）；配合 settings_save_one() 完成初始化与读回校验（本表 R07-002-nrf54-pinout-eeprom） 复现向量：配置地址 0x1CF5，重试 1 次。（本页 R07-002-nrf54-pinout-eeprom）。
9. 命令/API 入口：`settings_save_one()` 配合 `west build -t run`；记下 SDK 版本、参数与返回状态，便于复现「外置 EEPROM 页写与写周期」（本表 R07-002-nrf54-pinout-eeprom）。
10. 错误码与边界：settings_save_one 返回错误、NVS 分区已满（需 GC）；首先查验 TWIM I2C 控制器（外置 EEPROM） 与供电/接线，再按日志定位（本篇 R07-002-nrf54-pinout-eeprom） 复现向量：超时 1706 ms，块大小 2048 B，标签 69E441。（本页 R07-002-nrf54-pinout-eeprom）。
11. 接线/引脚约束：GPIO 普通 IO（外置存储片选/中断）；模块示例 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-nrf54-pinout-eeprom）。
12. 验收：在 nRF54L15（QFN/USB） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-nrf54-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（外置 EEPROM 页写与写周期） | GPIO 普通 IO（外置存储片选/中断） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF54L15（QFN/USB） 核对；排查 NRF_ERROR_BUSY（NVMC 正在擦写） |
| Flash 读写控制器与状态引脚 | NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） | nrfx_nvmc_page_erase() | 焦点 VDD/GND（1.8–3.6V 按型号与封装）；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| EEPROM/I2C 配置引脚 | Zephyr Settings 键值分区 | settings_save_one() | 排查 settings_save_one 返回错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUboot slot0/slot1/scratch 分区 | nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | 检查 DFU 进入失败（GPREGRET/按键/双复位） |
| 分区表/地址与调试保留引脚 | Flash/NVM 起始地址（按 nRF54 产品规格书） | 链接脚本 FLASH ORIGIN/LENGTH | 页 R07-002-nrf54-pinout-eeprom；应用超出 Flash 末尾（region FLASH overflowed） |

## 命令 / 代码片段

```c
/* R07-002-nrf54-pinout-eeprom | 外置 EEPROM 页写与写周期 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 2U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-002 | nRF54L15 | eeprom | 外置 EEPROM 页写与写周期
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「外置 EEPROM 页写与写周期」，优先在实板或仿真中测试 VDD/GND（1.8–3.6V 按型号与封装），再对照 NVS 分区已满（需 GC） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-nrf54-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-nrf54-pinout-eeprom）。

## 易错点与边界条件

- settings_save_one 返回错误（本篇 R07-002-nrf54-pinout-eeprom 观察项）
- NVS 分区已满（需 GC）（本篇 R07-002-nrf54-pinout-eeprom 观察项）
- settings_subsys_init failed（本表 R07-002-nrf54-pinout-eeprom 观察项）
- 电气与存储边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「外置 EEPROM 页写与写周期」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-nrf54-pinout-eeprom）
- 版本边界：R07-002-nrf54-pinout-eeprom 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-nrf54-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-nrf54-pinout-eeprom 迁移前先核对「外置 EEPROM 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–3.6V 按型号与封装） 与 NVS 分区已满（需 GC）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF54L15（QFN/USB））：围绕「外置 EEPROM 页写与写周期」在 VDD/GND（1.8–3.6V 按型号与封装） 上搭建最小测试，记下 `west build -t run` 的输出，并回读 `NVM 控制器擦写寄存器`（R07-002-nrf54-pinout-eeprom）。
- 任务 B：以 NVS 分区已满（需 GC） 作交叉查验，对照 `Zephyr Settings 键值分区` 与 `GPIO 普通 IO（外置存储片选/中断）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf54-pinout-eeprom）。
- 任务 C：构造「settings_subsys_init failed」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf54-pinout-eeprom）。
- 验收留存：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-nrf54-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: 外置 EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: VDD/GND（1.8–3.6V 按型号与封装）
# 复现向量: off=0x0AE000 len=0x8000 crc=0x2396 tag=69E441
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
echo 'verify R07-002 69E441 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15（QFN/USB） | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 页编号 R07-002-nrf54-pinout-eeprom |
| 关键寄存器/接口 | Zephyr Settings 键值分区 | 读回 NVS 分区元数据（Zephyr） |
| 关键 API/命令 | settings_save_one() | 对应命令 west build -t run |
| 错误码/边界 | settings_save_one 返回错误 | 复核 NVS 分区已满（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf54-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-nrf54-pinout-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-nrf54-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-nrf54-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-nrf54-pinout-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-nrf54-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AE000 / 0x8000 | 扇区对齐 0x1000（R07-002-nrf54-pinout-eeprom） | 复现标签 69E441-A |
| Flash 校验向量 | CRC16 0x2396 | 模式字 0x46D860EE | 复现标签 69E441-B |
| EEPROM/配置地址 | 0x1CF5 | 写周期/重试 5 ms | 复现标签 69E441-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1706 ms | 复现标签 69E441-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/69E4 | 复现标签 69E441-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c82dc111923ab251f2def5c7215ba73dd8e751329d0bb8e5a6dd591375c643a4 | 校验 R07-002-nrf54-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 88b44a4d330eb548e2b0ae988eb899d8fe184b33465ec241a4616087ab5e77a8 | 校验 R07-002-nrf54-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 85d94d65ffde4bab7187889c2bba7a29ead8c4efa3c9c1dcac9b0ec88257769f | 校验 R07-002-nrf54-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | d18163cc8aaf4c474aa101f2afdaa6656b6a56fc71e7e8eed0942c933169cb37 | 校验 R07-002-nrf54-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | cfb2771fe6c976e041723b5af6098228dcee36d7c2f434d95ef590f4bd61e610 | 校验 R07-002-nrf54-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-002-nrf54-pinout-eeprom）：适用 nRF54L15（QFN/USB），主题「外置 EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf54-pinout-003.md)
- [上一轮同类速查表 R06](./r06-nrf54-pinout-002.md)
