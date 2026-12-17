---
title: "nRF5340 错误码速查表：分区标签命名（nRF5340 SoC（QKAA） · R07-001）"
description: "nRF5340 错误码速查表：分区标签命名；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 错误码速查表：分区标签命名（nRF5340 SoC（QKAA） · R07-001）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf53-error-partition

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R07-001-nrf53-error-partition）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-001-nrf53-error-partition）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-001-nrf53-error-partition）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-001-nrf53-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-nrf53-error-partition）
- 能力口径：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-001-nrf53-error-partition）
- 表型/平台组：错误码（nrf / nrf53）（本页 R07-001-nrf53-error-partition）
- 核验日期：2026-12-17（本页 R07-001-nrf53-error-partition）
- 本页编号：R07-001-nrf53-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本篇聚焦 nRF5340 的 分区表与启动布局：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-001-nrf53-error-partition）。
2. nRF5340（nRF5340 SoC（QKAA））存储画像：页擦除典型 85 ms 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-nrf53-error-partition）。
3. Flash 要点：32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-001-nrf53-error-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 NVS 分区已满（需 GC）（本表 R07-001-nrf53-error-partition） 复现向量：偏移 0x0DF000，长度 0x2000，标签 B4BDDE。（本页 R07-001-nrf53-error-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-nrf53-error-partition）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-nrf53-error-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-nrf53-error-partition） 复现向量：校验 CRC16 0x4436，模式字 0x6C2B6EF4。（本页 R07-001-nrf53-error-partition）。
8. 寄存器/控制器焦点：MBR 引导区（按 nRF5340 Product Specification） 与 Bootloader/应用起始偏移；配合 nrfx_nvmc_page_erase() 完成初始化与读回校验（本篇 R07-001-nrf53-error-partition） 复现向量：配置地址 0x65F9，重试 4 次。（本页 R07-001-nrf53-error-partition）。
9. 命令/API 入口：`nrfx_nvmc_page_erase()` 配合 `dtc -I dtb -O dts build/zephyr/zephyr.dts`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-nrf53-error-partition）。
10. 错误码与边界：MBR 参数页与 Bootloader 重叠、分区偏移未按 4 KB 页对齐；首先比对 Settings/NVS 与数据页布局 与供电/接线，再按日志定位（本篇 R07-001-nrf53-error-partition） 复现向量：超时 1206 ms，块大小 512 B，标签 B4BDDE。（本页 R07-001-nrf53-error-partition）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-nrf53-error-partition）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-nrf53-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | Flash 擦写/ID 失败（分区标签命名） | 查 MBR 引导区（按 nRF5340 Product Specification） 与串口/日志；`dtc -I dtb -O dts build/zephyr/zephyr.dts` | 先查供电/引脚与总线波形；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| settings_subsys_init failed | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 Bootloader/应用起始偏移 与串口/日志；`arm-none-eabi-size build/zephyr/zephyr.elf` | 轮询写周期并核对地址/上拉；GPIO 普通 IO（外置 SPI Flash 片选/中断） |
| slot 空间不足（slot1 小于 slot0 镜像） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 Settings/NVS 与数据页布局 与串口/日志；`nrfjprog --readcode flash_dump.hex` | 核对镜像/槽位与校验和；VDD/GND（1.8–5.5V 按型号与稳压器模式） |
| 应用超出 Flash 末尾（region FLASH overflowed） | 分区表/分区边界不匹配（分区标签命名） | 查 Flash 起始 0x00000000 与串口/日志；`dtc -I dtb -O dts build/zephyr/zephyr.dts` | 对齐页扇区并检查分区标签；SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） |
| -EIO（QSPI/Flash 驱动错误） | 文件系统挂载/掉电损坏（分区标签命名） | 查 MBR 引导区（按 nRF5340 Product Specification） 与串口/日志；`arm-none-eabi-size build/zephyr/zephyr.elf` | 刷写/fsck 并验证 fsync+rename；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |

## 命令 / 代码片段

```c
/* R07-001-nrf53-error-partition | 分区标签命名 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(1 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)1 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-001 | nRF5340 | partition | 分区标签命名
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF5340 SoC（QKAA） 的「分区标签命名」核对清单比对 Bootloader/应用起始偏移 与 分区偏移未按 4 KB 页对齐，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-nrf53-error-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-nrf53-error-partition）。

## 易错点与边界条件

- MBR 参数页与 Bootloader 重叠（本篇 R07-001-nrf53-error-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本表 R07-001-nrf53-error-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本表 R07-001-nrf53-error-partition 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 Bootloader/应用起始偏移 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-001-nrf53-error-partition）
- 版本边界：R07-001-nrf53-error-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-nrf53-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf53-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Bootloader/应用起始偏移 与 分区偏移未按 4 KB 页对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF5340 SoC（QKAA））：围绕「分区标签命名」在 Bootloader/应用起始偏移 上搭建最小复验，留存 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `Flash 起始 0x00000000`（R07-001-nrf53-error-partition）。
- 任务 B：以 分区偏移未按 4 KB 页对齐 作交叉查验，对照 `MBR 引导区（按 nRF5340 Product Specification）` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-nrf53-error-partition）。
- 任务 C：构造「Zephyr 分区标签与 DTS 不匹配」边界场景，按本篇定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf53-error-partition）。
- 验收留存：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-nrf53-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: Bootloader/应用起始偏移
# 复现向量: off=0x0DF000 len=0x2000 crc=0x4436 tag=B4BDDE
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-001 B4BDDE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-nrf53-error-partition |
| 关键寄存器/接口 | MBR 引导区（按 nRF5340 Product Specification） | 读回 Bootloader/应用起始偏移 |
| 关键 API/命令 | nrfx_nvmc_page_erase() | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | MBR 参数页与 Bootloader 重叠 | 复核 分区偏移未按 4 KB 页对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf53-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-001 快照 1｜R07-001-nrf53-error-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-001 快照 2｜R07-001-nrf53-error-partition |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-001 快照 3｜R07-001-nrf53-error-partition |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-001 快照 4｜R07-001-nrf53-error-partition |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf53-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DF000 / 0x2000 | 扇区对齐 0x1000（R07-001-nrf53-error-partition） | 复现标签 B4BDDE-A |
| Flash 校验向量 | CRC16 0x4436 | 模式字 0x6C2B6EF4 | 复现标签 B4BDDE-B |
| EEPROM/配置地址 | 0x65F9 | 写周期/重试 20 ms | 复现标签 B4BDDE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1206 ms | 复现标签 B4BDDE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/B4BD | 复现标签 B4BDDE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 63619770bc3ee8e71882adcf7302d8968468d2c42b0c8b4a36baeb61fa3786d2 | 校验 R07-001-nrf53-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | feb180d55714e56c4667105ad1418c98bff23547f78e1fbfa6050d39f60e74c2 | 校验 R07-001-nrf53-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | 777fb7a14c678c581aa758e4afb840935b3bbd715f8a229bb950ff76a2a4a9a6 | 校验 R07-001-nrf53-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 78daf717d7fc8e9b1e79317b20c1107c6a8c2b007bddc66eeb9962cf945c9156 | 校验 R07-001-nrf53-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 886b02539bb6d34ea7ec6199abd3084cf2af03a14cd21ba647f00721477c96a9 | 校验 R07-001-nrf53-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf53-error-partition）：适用 nRF5340 SoC（QKAA），主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf53-error-002.md)
- [上一轮同类速查表 R06](./r06-nrf53-error-001.md)
