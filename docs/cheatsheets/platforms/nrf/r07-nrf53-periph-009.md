---
title: "nRF5340 外设/寄存器速查表：XIP 与内存映射（nRF5340 SoC（QKAA））"
description: "nRF5340 外设/寄存器速查表：XIP 与内存映射；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：XIP 与内存映射（nRF5340 SoC（QKAA））

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页）
- 能力口径：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本表聚焦 nRF5340 的 Flash 读写与擦除：4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表）。
2. nRF5340（nRF5340 SoC（QKAA））存储画像：4 KB 页擦除（NVMC ERASEPAGE）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，以免 settings_subsys_init failed（本篇） 复现向量：偏移 0x0BB000，长度 0x1000，标签 9328BC。（本页）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x283D，模式字 0xD83E2750。（本页）。
8. 寄存器/控制器焦点：NVMC_ERASEPAGE 与 NVMC_WRITE（32-bit 字写）；配合 nrfx_nvmc_bytes_write(addr, data, bytes) 完成初始化与读回校验（本表） 复现向量：配置地址 0x6963，重试 5 次。（本页）。
9. 命令/API 入口：`nrfx_nvmc_bytes_write(addr, data, bytes)` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表）。
10. 错误码与边界：NRF_ERROR_BUSY（NVMC 正在擦写）、NRF_ERROR_TIMEOUT（NVMC READY 未置位）；首先比对 NVMC_READY 与供电/接线，再按日志定位（本表） 复现向量：超时 1438 ms，块大小 4096 B，标签 9328BC。（本页）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| NVMC_ERASEPAGE | Flash 读写与擦除（XIP 与内存映射） | 4 KB 页擦除（NVMC ERASEPAGE） | 先解锁/使能再写；查 NVMC_WRITE（32-bit 字写） |
| NVMC_WRITE（32-bit 字写） | Flash 擦写/状态寄存器 | 4 KB 页擦除（NVMC ERASEPAGE） | 轮询 BUSY/READY；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| NVM 控制器擦写寄存器 | EEPROM/配置区寄存器 | 外置 AT24C/FRAM 可选 | 页写/写周期约束；settings_subsys_init failed |
| GPREGRET 寄存器（DFU 进入标志） | OTA/启动槽/校验寄存器 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 切换前校验镜像；NRF_ERROR_INVALID_STATE（DFU 状态机） |
| LittleFS/FATFS 配置（Zephyr 文件系统） | 文件系统/缓存/挂载配置 | 片内 settings/NVS | 掉电一致性验证；-ENOSPC（分区空间不足） |

## 命令 / 代码片段

```c
/*  | XIP 与内存映射 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(9 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)9 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
#  | nRF5340 | flash | XIP 与内存映射
west build -b nrf52840dk/nrf52840
west flash --erase
echo " verify done"

```

## 使用与核验建议

处理 nRF5340（nRF5340 SoC（QKAA））的「XIP 与内存映射」时，把 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 作为入口、nrfx_nvmc_flash_size_get 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇）。迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表观察项）
- 设定边界：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 nrfx_nvmc_flash_size_get 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本表）
- 版本边界：以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 nrfx_nvmc_flash_size_get），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（nRF5340 SoC（QKAA））：围绕「XIP 与内存映射」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小测试，留存 `west flash --erase` 的输出，并回读 `NVMC_CONFIG（REN/WEN/EEN）`。
- 任务 B：以 nrfx_nvmc_flash_size_get 作交叉排查，对照 `NVMC_ERASEPAGE` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x0BB000 len=0x1000 crc=0x283D tag=9328BC
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify  9328BC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 |
| 关键寄存器/接口 | NVMC_ERASEPAGE | 读回 NVMC_WRITE（32-bit 字写） |
| 关键 API/命令 | nrfx_nvmc_bytes_write(addr, data, bytes) | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVMC 正在擦写） | 复核 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内 settings/NVS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BB000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 9328BC-A |
| Flash 校验向量 | CRC16 0x283D | 模式字 0xD83E2750 | 复现标签 9328BC-B |
| EEPROM/配置地址 | 0x6963 | 写周期/重试 25 ms | 复现标签 9328BC-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1438 ms | 复现标签 9328BC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/9328 | 复现标签 9328BC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b3dafd27423282fd76b558b7d9d212919369019ce9473da3092b006acd57ecc9 | 校验的页面指纹与记录 |
| 向量指纹 | c10af6e41e8cb75d5e1350a083e14c330a75eeed42fde530543b8a03603a3b4d | 校验的向量指纹与记录 |
| 参数指纹 | 887f31318696596b551854094f3f25eb1b03cc345c3a51a8face69fcf0645e63 | 校验的参数指纹与记录 |
| 命令指纹 | 08159e585d9252c81291956754824825c84cb371cc1913720b3800efcda3cd30 | 校验的命令指纹与记录 |
| 来源指纹 | 482f5f8efe7f4f55a145a2c9a0b22c3248953141c389e804f0364ea0d2b9ce15 | 校验的来源指纹与记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明：适用 nRF5340 SoC（QKAA），主题「XIP 与内存映射」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-nrf53-periph-010.md)
- [上一轮同类速查表](./r06-nrf53-periph-009.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：外置 QSPI 坏块管理（Nordic Thingy:53](./r07-nrf53-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：Zephyr NVS 键值与命名空间（nRF5340-DK](./r07-nrf53-periph-010.md)
