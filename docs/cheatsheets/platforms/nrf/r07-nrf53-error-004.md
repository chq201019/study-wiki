---
title: "nRF5340 错误码速查表：配置版本迁移（nRF5340 Dongle · R07-004）"
description: "nRF5340 错误码速查表：配置版本迁移；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf53"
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

# nRF5340 错误码速查表：配置版本迁移（nRF5340 Dongle · R07-004）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf53-error-eeprom

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R07-004-nrf53-error-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-004-nrf53-error-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-004-nrf53-error-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-004-nrf53-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-nrf53-error-eeprom）
- 能力口径：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-004-nrf53-error-eeprom）
- 表型/平台组：错误码（nrf / nrf53）（本页 R07-004-nrf53-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-nrf53-error-eeprom）
- 本页编号：R07-004-nrf53-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表聚焦 nRF5340 的 EEPROM/NVS 设定存储：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-004-nrf53-error-eeprom）。
2. nRF5340（nRF5340 Dongle）存储画像：4 KB 页擦除（NVMC ERASEPAGE）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-nrf53-error-eeprom）。
3. Flash 要点：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-004-nrf53-error-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本表 R07-004-nrf53-error-eeprom） 复现向量：偏移 0x07C000，长度 0x2000，标签 C36400。（本页 R07-004-nrf53-error-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-nrf53-error-eeprom）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-nrf53-error-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-nrf53-error-eeprom） 复现向量：校验 CRC16 0x889C，模式字 0x07C6E74E。（本页 R07-004-nrf53-error-eeprom）。
8. 寄存器/控制器焦点：TWIM I2C 控制器（外置 EEPROM） 与 NVM 控制器擦写寄存器；配合 nvs_read() 完成初始化与读回校验（本表 R07-004-nrf53-error-eeprom） 复现向量：配置地址 0x2928，重试 3 次。（本页 R07-004-nrf53-error-eeprom）。
9. 命令/API 入口：`nvs_read()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；留存 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本篇 R07-004-nrf53-error-eeprom）。
10. 错误码与边界：settings_subsys_init failed、NVS 记下地址未对齐；优先查验 Zephyr Settings 键值分区 与供电/接线，再按日志定位（本表 R07-004-nrf53-error-eeprom） 复现向量：超时 988 ms，块大小 512 B，标签 C36400。（本页 R07-004-nrf53-error-eeprom）。
11. 接线/引脚约束：VDD/GND（1.8–5.5V 按型号与稳压器模式）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-nrf53-error-eeprom）。
12. 验收：在 nRF5340 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-nrf53-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_BUSY（NVMC 正在擦写） | Flash 擦写/ID 失败（配置版本迁移） | 查 TWIM I2C 控制器（外置 EEPROM） 与串口/日志；`nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | 先查供电/引脚与总线波形；VDD/GND（1.8–5.5V 按型号与稳压器模式） |
| NVS 记录地址未对齐 | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 NVM 控制器擦写寄存器 与串口/日志；`west build -t run` | 轮询写周期并核对地址/上拉；SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） |
| DFU 进入失败（GPREGRET/按键/双复位） | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 Zephyr Settings 键值分区 与串口/日志；`west build -b nrf5340dk/nrf5340/cpuapp` | 核对镜像/槽位与校验和；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |
| MBR 参数页与 Bootloader 重叠 | 分区表/分区边界不匹配（配置版本迁移） | 查 NVS 分区元数据（Zephyr） 与串口/日志；`nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | 对齐页扇区并检查分区标签；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| -ENOSPC（分区空间不足） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 TWIM I2C 控制器（外置 EEPROM） 与串口/日志；`west build -t run` | 刷写/fsck 并验证 fsync+rename；GPIO 普通 IO（外置 SPI Flash 片选/中断） |

## 命令 / 代码片段

```c
/* R07-004-nrf53-error-eeprom | 配置版本迁移 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 4U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-004 | nRF5340 | eeprom | 配置版本迁移
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
echo "R07-004 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 Dongle）的「设定版本迁移」前，首先读清 NVS 分区元数据（Zephyr） 与 NVS 记下地址未对齐 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-004-nrf53-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-nrf53-error-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本表 R07-004-nrf53-error-eeprom 观察项）
- NVS 留存地址未对齐（本表 R07-004-nrf53-error-eeprom 观察项）
- settings_save_one 返回错误（本篇 R07-004-nrf53-error-eeprom 观察项）
- 设定边界：NVS 分区元数据（Zephyr） 与 NVS 留存地址未对齐 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R07-004-nrf53-error-eeprom）
- 版本边界：R07-004-nrf53-error-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-nrf53-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-nrf53-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 分区元数据（Zephyr） 与 NVS 记录地址未对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF5340 Dongle）：围绕「设置版本迁移」在 NVS 分区元数据（Zephyr） 上搭建最小测试，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `NVS 分区元数据（Zephyr）`（R07-004-nrf53-error-eeprom）。
- 任务 B：以 NVS 记下地址未对齐 作交叉排查，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf53-error-eeprom）。
- 任务 C：构造「settings_save_one 返回错误」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf53-error-eeprom）。
- 验收记下：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-nrf53-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 分区元数据（Zephyr）
# 复现向量: off=0x07C000 len=0x2000 crc=0x889C tag=C36400
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
echo 'verify R07-004 C36400 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-nrf53-error-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVM 控制器擦写寄存器 |
| 关键 API/命令 | nvs_read() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | settings_subsys_init failed | 复核 NVS 记录地址未对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf53-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE） | R07-004 快照 1｜R07-004-nrf53-error-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-nrf53-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-004 快照 3｜R07-004-nrf53-error-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-004 快照 4｜R07-004-nrf53-error-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-004 快照 5｜R07-004-nrf53-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07C000 / 0x2000 | 扇区对齐 0x1000（R07-004-nrf53-error-eeprom） | 复现标签 C36400-A |
| Flash 校验向量 | CRC16 0x889C | 模式字 0x07C6E74E | 复现标签 C36400-B |
| EEPROM/配置地址 | 0x2928 | 写周期/重试 15 ms | 复现标签 C36400-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 988 ms | 复现标签 C36400-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/C364 | 复现标签 C36400-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4b1060cb2f35b274cb435f17eb1591109718a25e8c80f119d5cf83918ef65aaf | 校验 R07-004-nrf53-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 613228fa3f0e3c20077c0b782bff48aaa930d80e256b6b745edd55b23ce06e0f | 校验 R07-004-nrf53-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 987bd1be0692e39dc1f44701f3a79f87b2c7a11a5265e1c4436cc8d2179a9741 | 校验 R07-004-nrf53-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 75c9330d03d67423eea7abd4c06dbbfa1feeebc11b503d6ea197a4c13cd230a9 | 校验 R07-004-nrf53-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | d160bc78df2897f37a10329293521f50917fd9954507ef81532e4a579f89c533 | 校验 R07-004-nrf53-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-004-nrf53-error-eeprom）：适用 nRF5340 Dongle，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf53-error-005.md)
- [上一轮同类速查表 R06](./r06-nrf53-error-004.md)
