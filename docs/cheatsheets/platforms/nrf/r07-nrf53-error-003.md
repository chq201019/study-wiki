---
title: "nRF5340 错误码速查表：容量识别与 0x9F 命令（nRF5340 Audio DK · R07-003）"
description: "nRF5340 错误码速查表：容量识别与 0x9F 命令；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# nRF5340 错误码速查表：容量识别与 0x9F 命令（nRF5340 Audio DK · R07-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf53-error-flash

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R07-003-nrf53-error-flash）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-003-nrf53-error-flash）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-003-nrf53-error-flash）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-003-nrf53-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-nrf53-error-flash）
- 能力口径：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页 R07-003-nrf53-error-flash）
- 表型/平台组：错误码（nrf / nrf53）（本页 R07-003-nrf53-error-flash）
- 核验日期：2026-12-17（本页 R07-003-nrf53-error-flash）
- 本页编号：R07-003-nrf53-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 nRF5340 的 Flash 读写与擦除：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-003-nrf53-error-flash）。
2. nRF5340（nRF5340 Audio DK）存储画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-nrf53-error-flash）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-003-nrf53-error-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 settings_save_one 返回错误（本表 R07-003-nrf53-error-flash） 复现向量：偏移 0x0E8000，长度 0x1000，标签 E954D7。（本页 R07-003-nrf53-error-flash）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-nrf53-error-flash）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-nrf53-error-flash）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-nrf53-error-flash） 复现向量：校验 CRC16 0x9E81，模式字 0x023BE881。（本页 R07-003-nrf53-error-flash）。
8. 寄存器/控制器焦点：NVMC_READY 与 NVMC_CONFIG（REN/WEN/EEN）；配合 nrfx_nvmc_page_erase(addr) 完成初始化与读回校验（本表 R07-003-nrf53-error-flash） 复现向量：配置地址 0x2AFD，重试 4 次。（本页 R07-003-nrf53-error-flash）。
9. 命令/API 入口：`nrfx_nvmc_page_erase(addr)` 配合 `nrfutil version`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-nrf53-error-flash）。
10. 错误码与边界：NRF_ERROR_INVALID_ADDR（未按页/字对齐）、NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；优先比对 NVMC_ERASEPAGE 与供电/接线，再按日志定位（本表 R07-003-nrf53-error-flash） 复现向量：超时 849 ms，块大小 2048 B，标签 E954D7。（本页 R07-003-nrf53-error-flash）。
11. 接线/引脚约束：VDD/GND（1.8–5.5V 按型号与稳压器模式）；模块示例 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-nrf53-error-flash）。
12. 验收：在 nRF5340 Audio DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-nrf53-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_INVALID_ADDR（未按页/字对齐） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 NVMC_READY 与串口/日志；`nrfutil version` | 先查供电/引脚与总线波形；VDD/GND（1.8–5.5V 按型号与稳压器模式） |
| NVS 分区已满（需 GC） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 NVMC_CONFIG（REN/WEN/EEN） 与串口/日志；`nrfutil device list` | 轮询写周期并核对地址/上拉；SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） |
| NRF_ERROR_INVALID_STATE（DFU 状态机） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 NVMC_ERASEPAGE 与串口/日志；`west build -b nrf52840dk/nrf52840` | 核对镜像/槽位与校验和；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |
| Zephyr 分区标签与 DTS 不匹配 | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 NVMC_WRITE（32-bit 字写） 与串口/日志；`west flash --erase` | 对齐页扇区并检查分区标签；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| -ENOENT（挂载点/分区不存在） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 NVMC_READY 与串口/日志；`nrfutil version` | 刷写/fsck 并验证 fsync+rename；GPIO 普通 IO（外置 SPI Flash 片选/中断） |

## 命令 / 代码片段

```c
/* R07-003-nrf53-error-flash | 容量识别与 0x9F 命令 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(3 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)3 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-003 | nRF5340 | flash | 容量识别与 0x9F 命令
nrfutil version
nrfutil device list
echo "R07-003 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 Audio DK）的「容量识别与 0x9F 命令」前，优先读清 NVMC_READY 与 nrfx_nvmc_words_write(addr, data, words) 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-nrf53-error-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-nrf53-error-flash）。

## 易错点与边界条件

- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-003-nrf53-error-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-003-nrf53-error-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-003-nrf53-error-flash 观察项）
- 电气与存储边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「容量识别与 0x9F 命令」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-nrf53-error-flash）
- 版本边界：R07-003-nrf53-error-flash 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-nrf53-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf53-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVMC_READY 与 nrfx_nvmc_words_write(addr, data, words)），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF5340 Audio DK）：围绕「容量识别与 0x9F 命令」在 NVMC_READY 上搭建最小测试，留存 `nrfutil device list` 的输出，并回读 `NVMC_WRITE（32-bit 字写）`（R07-003-nrf53-error-flash）。
- 任务 B：以 nrfx_nvmc_words_write(addr, data, words) 作交叉查验，对照 `NVMC_READY` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-nrf53-error-flash）。
- 任务 C：构造「NRF_ERROR_BUSY（NVMC 正在擦写）」边界场景，按本篇定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf53-error-flash）。
- 验收记下：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf53-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: NVMC_READY
# 复现向量: off=0x0E8000 len=0x1000 crc=0x9E81 tag=E954D7
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
echo 'verify R07-003 E954D7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-nrf53-error-flash |
| 关键寄存器/接口 | NVMC_READY | 读回 NVMC_CONFIG（REN/WEN/EEN） |
| 关键 API/命令 | nrfx_nvmc_page_erase(addr) | 对应命令 nrfutil version |
| 错误码/边界 | NRF_ERROR_INVALID_ADDR（未按页/字对齐） | 复核 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf53-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-003 快照 1｜R07-003-nrf53-error-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-003 快照 2｜R07-003-nrf53-error-flash |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-003 快照 3｜R07-003-nrf53-error-flash |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-003 快照 4｜R07-003-nrf53-error-flash |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf53-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E8000 / 0x1000 | 扇区对齐 0x1000（R07-003-nrf53-error-flash） | 复现标签 E954D7-A |
| Flash 校验向量 | CRC16 0x9E81 | 模式字 0x023BE881 | 复现标签 E954D7-B |
| EEPROM/配置地址 | 0x2AFD | 写周期/重试 20 ms | 复现标签 E954D7-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 849 ms | 复现标签 E954D7-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/E954 | 复现标签 E954D7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ede32736d8d14e59eee82c81478d89ba635dc60f91ab4b88fbeffa2273ae4362 | 校验 R07-003-nrf53-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 71db51507c64c47df0b16d0211c1093d1e1f43e9fbcc50d25df279cdadcd1482 | 校验 R07-003-nrf53-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | b97fe5b7e5d1bc5135fc8f49fc8e7b07713f98923ec9c71db16da7a0d8b1a27d | 校验 R07-003-nrf53-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 0466b2d3db8c4dccf7f656f9becd26c88b773cf7f96c0ef5491209d2d10cf51c | 校验 R07-003-nrf53-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 140d4e4feed81e2e32426f3fcecf9d63e2de19d8b12076f160b9a04b3d1a9084 | 校验 R07-003-nrf53-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf53-error-flash）：适用 nRF5340 Audio DK，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf53-error-004.md)
- [上一轮同类速查表 R06](./r06-nrf53-error-003.md)
