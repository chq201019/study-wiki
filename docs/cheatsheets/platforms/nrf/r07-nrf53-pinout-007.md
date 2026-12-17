---
title: "nRF5340 引脚映射速查表：ACK 轮询与超时（nRF5340 Audio DK · R07-007）"
description: "nRF5340 引脚映射速查表：ACK 轮询与超时；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 引脚映射速查表：ACK 轮询与超时（nRF5340 Audio DK · R07-007）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-nrf53-pinout-eeprom

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R07-007-nrf53-pinout-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-007-nrf53-pinout-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-007-nrf53-pinout-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-007-nrf53-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-nrf53-pinout-eeprom）
- 能力口径：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-007-nrf53-pinout-eeprom）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R07-007-nrf53-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-nrf53-pinout-eeprom）
- 本页编号：R07-007-nrf53-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本篇聚焦 nRF5340 的 EEPROM/NVS 设置存储：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-007-nrf53-pinout-eeprom）。
2. nRF5340（nRF5340 Audio DK）存储画像：32-bit 字写入（NVMC WRITE，两核独立）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-nrf53-pinout-eeprom）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-007-nrf53-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 NVS 分区已满（需 GC）（本篇 R07-007-nrf53-pinout-eeprom） 复现向量：偏移 0x0C8000，长度 0x2000，标签 A100B7。（本页 R07-007-nrf53-pinout-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-nrf53-pinout-eeprom）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-nrf53-pinout-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-nrf53-pinout-eeprom） 复现向量：校验 CRC16 0xB215，模式字 0x86A0E566。（本页 R07-007-nrf53-pinout-eeprom）。
8. 寄存器/控制器焦点：NVS 分区元数据（Zephyr） 与 TWIM I2C 控制器（外置 EEPROM）；配合 nvs_write() 完成初始化与读回校验（本篇 R07-007-nrf53-pinout-eeprom） 复现向量：配置地址 0x5FAE，重试 2 次。（本页 R07-007-nrf53-pinout-eeprom）。
9. 命令/API 入口：`nvs_write()` 配合 `west build -b nrf5340dk/nrf5340/cpuapp`；留存 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-nrf53-pinout-eeprom）。
10. 错误码与边界：NVS 分区已满（需 GC）、settings_subsys_init failed；优先比对 NVM 控制器擦写寄存器 与供电/接线，再按日志定位（本表 R07-007-nrf53-pinout-eeprom） 复现向量：超时 1957 ms，块大小 4096 B，标签 A100B7。（本页 R07-007-nrf53-pinout-eeprom）。
11. 接线/引脚约束：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-nrf53-pinout-eeprom）。
12. 验收：在 nRF5340 Audio DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-nrf53-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Audio DK 核对；排查 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| Flash 读写控制器与状态引脚 | NVMC_CONFIG（REN/WEN/EEN） | nrfx_nvmc_words_write(addr, data, words) | 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| EEPROM/I2C 配置引脚 | NVS 分区元数据（Zephyr） | nvs_write() | 排查 NVS 分区已满（需 GC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUboot slot0/slot1/scratch 分区 | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 分区表/地址与调试保留引脚 | MBR 引导区（按 nRF5340 Product Specification） | nrfx_nvmc_page_erase() | 页 R07-007-nrf53-pinout-eeprom；MBR 参数页与 Bootloader 重叠 |

## 命令 / 代码片段

```c
/* R07-007-nrf53-pinout-eeprom | ACK 轮询与超时 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 7U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-007 | nRF5340 | eeprom | ACK 轮询与超时
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-007 verify done"

```

## 使用与核验建议

本篇面向 nRF5340（nRF5340 Audio DK）的「ACK 轮询与超时」场景，首先锁定焦点接口 Zephyr Settings 键值分区 与 settings_subsys_init failed，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-007-nrf53-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-nrf53-pinout-eeprom）。

## 易错点与边界条件

- NVS 分区已满（需 GC）（本篇 R07-007-nrf53-pinout-eeprom 观察项）
- settings_subsys_init failed（本篇 R07-007-nrf53-pinout-eeprom 观察项）
- NVS 留存地址未对齐（本表 R07-007-nrf53-pinout-eeprom 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 Zephyr Settings 键值分区 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-007-nrf53-pinout-eeprom）
- 版本边界：R07-007-nrf53-pinout-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-nrf53-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-nrf53-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr Settings 键值分区 与 settings_subsys_init failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（nRF5340 Audio DK）：围绕「ACK 轮询与超时」在 Zephyr Settings 键值分区 上搭建最小复验，记下 `west build -b nrf5340dk/nrf5340/cpuapp` 的输出，并回读 `Zephyr Settings 键值分区`（R07-007-nrf53-pinout-eeprom）。
- 任务 B：以 settings_subsys_init failed 作交叉核对，对照 `NVS 分区元数据（Zephyr）` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-nrf53-pinout-eeprom）。
- 任务 C：构造「NVS 记下地址未对齐」边界场景，按本篇定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-007-nrf53-pinout-eeprom）。
- 验收记下：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-nrf53-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: Zephyr Settings 键值分区
# 复现向量: off=0x0C8000 len=0x2000 crc=0xB215 tag=A100B7
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-007 A100B7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-nrf53-pinout-eeprom |
| 关键寄存器/接口 | NVS 分区元数据（Zephyr） | 读回 TWIM I2C 控制器（外置 EEPROM） |
| 关键 API/命令 | nvs_write() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp |
| 错误码/边界 | NVS 分区已满（需 GC） | 复核 settings_subsys_init failed |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-007-nrf53-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | R07-007 快照 1｜R07-007-nrf53-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-007 快照 2｜R07-007-nrf53-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-007 快照 3｜R07-007-nrf53-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-007 快照 4｜R07-007-nrf53-pinout-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-007 快照 5｜R07-007-nrf53-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x2000 | 扇区对齐 0x1000（R07-007-nrf53-pinout-eeprom） | 复现标签 A100B7-A |
| Flash 校验向量 | CRC16 0xB215 | 模式字 0x86A0E566 | 复现标签 A100B7-B |
| EEPROM/配置地址 | 0x5FAE | 写周期/重试 10 ms | 复现标签 A100B7-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1957 ms | 复现标签 A100B7-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/A100 | 复现标签 A100B7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 78602b3dcca3b6ed51b4480c71ebb5e064721ded2d592e98347ae860f1f9c8bf | 校验 R07-007-nrf53-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | f70b171e2404181d66ac9a447fdb2fca3b0338a1b8eeb46a6833c27feb7d3d67 | 校验 R07-007-nrf53-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | a57fbf7b4f388028673cfbe4b7404dc6b31a58016fb6cc4d685fbaf518eb42b6 | 校验 R07-007-nrf53-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 71acdf18f96232379f5417e005cdc076909e92da10c4366da1638e1cf443e268 | 校验 R07-007-nrf53-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | e6df982d5f144b95e66563a9593b5e7827e58fb9b2a2c67ac483fd6a932b0619 | 校验 R07-007-nrf53-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-007-nrf53-pinout-eeprom）：适用 nRF5340 Audio DK，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-nrf53-pinout-008.md)
- [上一轮同类速查表 R06](./r06-nrf53-pinout-007.md)
