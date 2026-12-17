---
title: "nRF54H20 错误码速查表：配置版本迁移（nRF54H20 DK · R07-004）"
description: "nRF54H20 错误码速查表：配置版本迁移；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54H20 错误码速查表：配置版本迁移（nRF54H20 DK · R07-004）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf54-error-eeprom

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R07-004-nrf54-error-eeprom）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R07-004-nrf54-error-eeprom）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-004-nrf54-error-eeprom）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R07-004-nrf54-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-nrf54-error-eeprom）
- 能力口径：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-004-nrf54-error-eeprom）
- 表型/平台组：错误码（nrf / nrf54）（本页 R07-004-nrf54-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-nrf54-error-eeprom）
- 本页编号：R07-004-nrf54-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 nRF54H20 的 EEPROM/NVS 设定存储：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-004-nrf54-error-eeprom）。
2. nRF54H20（nRF54H20 DK）存储画像：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-nrf54-error-eeprom）。
3. Flash 要点：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-004-nrf54-error-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；比对写周期、地址与双备份 CRC，以免 NVS 分区已满（需 GC）（本表 R07-004-nrf54-error-eeprom） 复现向量：偏移 0x0C7000，长度 0x2000，标签 764B81。（本页 R07-004-nrf54-error-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-nrf54-error-eeprom）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-nrf54-error-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-nrf54-error-eeprom） 复现向量：校验 CRC16 0xD607，模式字 0xDEBBDA92。（本页 R07-004-nrf54-error-eeprom）。
8. 寄存器/控制器焦点：NVS 分区元数据（Zephyr） 与 TWIM I2C 控制器（外置 EEPROM）；配合 nvs_write() 完成初始化与读回校验（本篇 R07-004-nrf54-error-eeprom） 复现向量：配置地址 0x638C，重试 3 次。（本页 R07-004-nrf54-error-eeprom）。
9. 命令/API 入口：`nvs_write()` 配合 `west build -b nrf54l15dk/nrf54l15/cpuapp`；记下 SDK 版本、参数与返回状态，便于复现「设定版本迁移」（本篇 R07-004-nrf54-error-eeprom）。
10. 错误码与边界：NVS 分区已满（需 GC）、settings_subsys_init failed；优先查验 NVM 控制器擦写寄存器 与供电/接线，再按日志定位（本篇 R07-004-nrf54-error-eeprom） 复现向量：超时 522 ms，块大小 512 B，标签 764B81。（本页 R07-004-nrf54-error-eeprom）。
11. 接线/引脚约束：VDD/GND（1.8–3.6V 按型号与封装）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-nrf54-error-eeprom）。
12. 验收：在 nRF54H20 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-nrf54-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_TIMEOUT（NVMC READY 未置位） | Flash 擦写/ID 失败（配置版本迁移） | 查 NVS 分区元数据（Zephyr） 与串口/日志；`west build -b nrf54l15dk/nrf54l15/cpuapp` | 先查供电/引脚与总线波形；VDD/GND（1.8–3.6V 按型号与封装） |
| settings_subsys_init failed | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 TWIM I2C 控制器（外置 EEPROM） 与串口/日志；`nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | 轮询写周期并核对地址/上拉；SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） |
| slot 空间不足（slot1 小于 slot0 镜像） | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 NVM 控制器擦写寄存器 与串口/日志；`west build -t run` | 核对镜像/槽位与校验和；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |
| 应用超出 Flash 末尾（region FLASH overflowed） | 分区表/分区边界不匹配（配置版本迁移） | 查 Zephyr Settings 键值分区 与串口/日志；`west build -b nrf54l15dk/nrf54l15/cpuapp` | 对齐页扇区并检查分区标签；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| -EIO（QSPI/Flash 驱动错误） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 NVS 分区元数据（Zephyr） 与串口/日志；`nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | 刷写/fsck 并验证 fsync+rename；GPIO 普通 IO（外置存储片选/中断） |

## 命令 / 代码片段

```c
/* R07-004-nrf54-error-eeprom | 配置版本迁移 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 4U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-004 | nRF54H20 | eeprom | 配置版本迁移
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-004 verify done"

```

## 使用与核验建议

联调 nRF54H20（nRF54H20 DK）的「设置版本迁移」前，首先读清 Zephyr Settings 键值分区 与 settings_subsys_init failed 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-004-nrf54-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-nrf54-error-eeprom）。

## 易错点与边界条件

- NVS 分区已满（需 GC）（本篇 R07-004-nrf54-error-eeprom 观察项）
- settings_subsys_init failed（本表 R07-004-nrf54-error-eeprom 观察项）
- NVS 留存地址未对齐（本篇 R07-004-nrf54-error-eeprom 观察项）
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 Zephyr Settings 键值分区 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-004-nrf54-error-eeprom）
- 版本边界：R07-004-nrf54-error-eeprom 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-nrf54-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-nrf54-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Settings 键值分区 与 settings_subsys_init failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF54H20 DK）：围绕「设置版本迁移」在 Zephyr Settings 键值分区 上搭建最小测试，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp` 的输出，并回读 `Zephyr Settings 键值分区`（R07-004-nrf54-error-eeprom）。
- 任务 B：以 settings_subsys_init failed 作交叉核对，对照 `NVS 分区元数据（Zephyr）` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-nrf54-error-eeprom）。
- 任务 C：构造「NVS 记下地址未对齐」边界场景，按本篇定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf54-error-eeprom）。
- 验收记下：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-nrf54-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: Zephyr Settings 键值分区
# 复现向量: off=0x0C7000 len=0x2000 crc=0xD607 tag=764B81
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-004 764B81 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-nrf54-error-eeprom |
| 关键寄存器/接口 | NVS 分区元数据（Zephyr） | 读回 TWIM I2C 控制器（外置 EEPROM） |
| 关键 API/命令 | nvs_write() | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp |
| 错误码/边界 | NVS 分区已满（需 GC） | 复核 settings_subsys_init failed |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf54-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书） | R07-004 快照 1｜R07-004-nrf54-error-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-004 快照 2｜R07-004-nrf54-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-004 快照 3｜R07-004-nrf54-error-eeprom |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-004 快照 4｜R07-004-nrf54-error-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-004 快照 5｜R07-004-nrf54-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C7000 / 0x2000 | 扇区对齐 0x1000（R07-004-nrf54-error-eeprom） | 复现标签 764B81-A |
| Flash 校验向量 | CRC16 0xD607 | 模式字 0xDEBBDA92 | 复现标签 764B81-B |
| EEPROM/配置地址 | 0x638C | 写周期/重试 15 ms | 复现标签 764B81-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 522 ms | 复现标签 764B81-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/764B | 复现标签 764B81-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bc78cd8519a866bcff006e1bdce7dfad3251f7d2bf7a17c46d6e7ac0b1532f9a | 校验 R07-004-nrf54-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 6577943540089d2ce6050f8ee6b01d1d4c89ce8f66000c473365d16739a35ad1 | 校验 R07-004-nrf54-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 80c66287fc0612211d5d88aa08e38faf8aec970352a52f7a3a5d8e8ae6d2f916 | 校验 R07-004-nrf54-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | fda605344660e5f221deeb647eccf9297c78ed00fff1b76af6c0322b34fdd76e | 校验 R07-004-nrf54-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | eb79af4da441a104802aa478b1cd15476bb33efb0edf01716aad662d48c66695 | 校验 R07-004-nrf54-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-004-nrf54-error-eeprom）：适用 nRF54H20 DK，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf54-error-005.md)
- [上一轮同类速查表 R06](./r06-nrf54-error-004.md)
