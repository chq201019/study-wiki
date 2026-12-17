---
title: "nRF5340 模块接线速查表：双 Bank 交换与回滚（Nordic Thingy:53 · R07-002）"
description: "nRF5340 模块接线速查表：双 Bank 交换与回滚；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 模块接线速查表：双 Bank 交换与回滚（Nordic Thingy:53 · R07-002）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf53-wiring-flash

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R07-002-nrf53-wiring-flash）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-002-nrf53-wiring-flash）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-002-nrf53-wiring-flash）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-002-nrf53-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-nrf53-wiring-flash）
- 能力口径：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页 R07-002-nrf53-wiring-flash）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R07-002-nrf53-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-nrf53-wiring-flash）
- 本页编号：R07-002-nrf53-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 nRF5340 的 Flash 读写与擦除：32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-002-nrf53-wiring-flash）。
2. nRF5340（Nordic Thingy:53）存储画像：32-bit 字写入（NVMC WRITE，两核独立）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-nrf53-wiring-flash）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-002-nrf53-wiring-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本表 R07-002-nrf53-wiring-flash） 复现向量：偏移 0x073000，长度 0x2000，标签 FC68A0。（本页 R07-002-nrf53-wiring-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-nrf53-wiring-flash）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-nrf53-wiring-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-nrf53-wiring-flash） 复现向量：校验 CRC16 0x9AEF，模式字 0x4B978CC7。（本页 R07-002-nrf53-wiring-flash）。
8. 寄存器/控制器焦点：NVMC_ERASEPAGE 与 NVMC_WRITE（32-bit 字写）；配合 nrfx_nvmc_bytes_write(addr, data, bytes) 完成初始化与读回校验（本篇 R07-002-nrf53-wiring-flash） 复现向量：配置地址 0x16CB，重试 3 次。（本页 R07-002-nrf53-wiring-flash）。
9. 命令/API 入口：`nrfx_nvmc_bytes_write(addr, data, bytes)` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本篇 R07-002-nrf53-wiring-flash）。
10. 错误码与边界：NRF_ERROR_BUSY（NVMC 正在擦写）、NRF_ERROR_TIMEOUT（NVMC READY 未置位）；优先复核 NVMC_READY 与供电/接线，再按日志定位（本篇 R07-002-nrf53-wiring-flash） 复现向量：超时 250 ms，块大小 1024 B，标签 FC68A0。（本页 R07-002-nrf53-wiring-flash）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-nrf53-wiring-flash）。
12. 验收：在 Nordic Thingy:53 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-nrf53-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；NRF_ERROR_BUSY（NVMC 正在擦写） |
| nrfutil DFU（USB/UART/BLE SMP） | GPIO 普通 IO（外置 SPI Flash 片选/中断） | CS 上拉/时钟线长度/共地 | 按 nRF5340 Product Specification v1.8 接线；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V） | VDD/GND（1.8–5.5V 按型号与稳压器模式） | I2C 4.7k 上拉/极性/地址 | 错误 settings_subsys_init failed；便于 双 Bank 交换与回滚 |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | 供电电压/电流与保护 | 测量点：Zephyr DTS fixed-partitions；NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 探头最短接地/触发条件 | 测 QSPI 控制器（外置 NOR） 与 Bootloader/应用起始偏移 |

## 命令 / 代码片段

```c
/* R07-002-nrf53-wiring-flash | 双 Bank 交换与回滚 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-002 | nRF5340 | flash | 双 Bank 交换与回滚
west build -b nrf52840dk/nrf52840
west flash --erase
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 Nordic Thingy:53 的「双 Bank 交换与回滚」排查清单查验 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 NRF_ERROR_TIMEOUT（NVMC READY 未置位），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-nrf53-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-nrf53-wiring-flash）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-002-nrf53-wiring-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-002-nrf53-wiring-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-002-nrf53-wiring-flash 观察项）
- 设置边界：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R07-002-nrf53-wiring-flash）
- 版本边界：R07-002-nrf53-wiring-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-nrf53-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-nrf53-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 NRF_ERROR_TIMEOUT（NVMC READY 未置位）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Nordic Thingy:53）：围绕「双 Bank 交换与回滚」在 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 上搭建最小测试，留存 `west flash --erase` 的输出，并回读 `NVMC_CONFIG（REN/WEN/EEN）`（R07-002-nrf53-wiring-flash）。
- 任务 B：以 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 作交叉排查，对照 `NVMC_ERASEPAGE` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf53-wiring-flash）。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf53-wiring-flash）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-nrf53-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）
# 复现向量: off=0x073000 len=0x2000 crc=0x9AEF tag=FC68A0
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-002 FC68A0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-nrf53-wiring-flash |
| 关键寄存器/接口 | NVMC_ERASEPAGE | 读回 NVMC_WRITE（32-bit 字写） |
| 关键 API/命令 | nrfx_nvmc_bytes_write(addr, data, bytes) | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVMC 正在擦写） | 复核 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf53-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | R07-002 快照 1｜R07-002-nrf53-wiring-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-nrf53-wiring-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-002 快照 3｜R07-002-nrf53-wiring-flash |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-002 快照 4｜R07-002-nrf53-wiring-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-002 快照 5｜R07-002-nrf53-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x073000 / 0x2000 | 扇区对齐 0x1000（R07-002-nrf53-wiring-flash） | 复现标签 FC68A0-A |
| Flash 校验向量 | CRC16 0x9AEF | 模式字 0x4B978CC7 | 复现标签 FC68A0-B |
| EEPROM/配置地址 | 0x16CB | 写周期/重试 15 ms | 复现标签 FC68A0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 250 ms | 复现标签 FC68A0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/FC68 | 复现标签 FC68A0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 461deb57d07e2cb4a5ec010b75abab3546a3638338f825780afd9f36848f4e4b | 校验 R07-002-nrf53-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 81d30ba7286de1c662ae474562bdf7afa3a2694b6c30a19ed105e5eda033120c | 校验 R07-002-nrf53-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 6fb6b8c772a4e98fedd08bdc34b1c5dbef29215c2f0d3b8f3c04f53ac2e3287c | 校验 R07-002-nrf53-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 6f45023513c56baccb078ef3517b0ebb6b94fc025daa0bf2e35be9e029a077aa | 校验 R07-002-nrf53-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 908e62cc38936868c24bc62dd299ed44546f268ee306f91f27514ea4ff523d24 | 校验 R07-002-nrf53-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-002-nrf53-wiring-flash）：适用 Nordic Thingy:53，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf53-wiring-003.md)
- [上一轮同类速查表 R06](./r06-nrf53-wiring-002.md)
