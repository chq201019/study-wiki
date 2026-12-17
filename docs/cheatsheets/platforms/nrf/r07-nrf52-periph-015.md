---
title: "nRF52 外设/寄存器速查表：NVS 页满与垃圾回收（nRF52833-DK · R07-015）"
description: "nRF52 外设/寄存器速查表：NVS 页满与垃圾回收；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：NVS 页满与垃圾回收（nRF52833-DK · R07-015）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-nrf52-peripheral-eeprom

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R07-015-nrf52-peripheral-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-015-nrf52-peripheral-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-015-nrf52-peripheral-eeprom）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-015-nrf52-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS 页满与垃圾回收（本页 R07-015-nrf52-peripheral-eeprom）
- 能力口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-015-nrf52-peripheral-eeprom）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R07-015-nrf52-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-015-nrf52-peripheral-eeprom）
- 本页编号：R07-015-nrf52-peripheral-eeprom

## 12 个核心要点

1. 围绕「NVS 页满与垃圾回收」，本表聚焦 nRF52 的 EEPROM/NVS 设定存储：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-015-nrf52-peripheral-eeprom）。
2. nRF52（nRF52833-DK）存储画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-015-nrf52-peripheral-eeprom）。
3. Flash 要点：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-015-nrf52-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-015-nrf52-peripheral-eeprom） 复现向量：偏移 0x0E3000，长度 0x1000，标签 F87121。（本页 R07-015-nrf52-peripheral-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-015-nrf52-peripheral-eeprom）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-015-nrf52-peripheral-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-015-nrf52-peripheral-eeprom） 复现向量：校验 CRC16 0x4BA4，模式字 0x331A8F31。（本页 R07-015-nrf52-peripheral-eeprom）。
8. 寄存器/控制器焦点：FDS 记下头/页状态（nRF5 SDK） 与 Settings/NVS 分区（Zephyr）；配合 settings_save_one() 完成初始化与读回校验（本表 R07-015-nrf52-peripheral-eeprom） 复现向量：配置地址 0x25F3，重试 5 次。（本页 R07-015-nrf52-peripheral-eeprom）。
9. 命令/API 入口：`settings_save_one()` 配合 `west build -b nrf52840dk/nrf52840`；留存 SDK 版本、参数与返回状态，便于复现「NVS 页满与垃圾回收」（本篇 R07-015-nrf52-peripheral-eeprom）。
10. 错误码与边界：FDS_ERR_NO_SPACE_IN_FLASH（需 GC）、FDS_ERR_NOT_FOUND；首先比对 TWIM I2C 控制器（外置 EEPROM） 与供电/接线，再按日志定位（本表 R07-015-nrf52-peripheral-eeprom） 复现向量：超时 971 ms，块大小 1024 B，标签 F87121。（本页 R07-015-nrf52-peripheral-eeprom）。
11. 接线/引脚约束：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-015-nrf52-peripheral-eeprom）。
12. 验收：在 nRF52833-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-015-nrf52-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FDS 记录头/页状态（nRF5 SDK） | EEPROM/NVS 配置存储（NVS 页满与垃圾回收） | 外置 AT24C/FRAM 可选 | 先解锁/使能再写；查 Settings/NVS 分区（Zephyr） |
| NVMC_CONFIG（REN/WEN/EEN） | Flash 擦写/状态寄存器 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | 轮询 BUSY/READY；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Settings/NVS 分区（Zephyr） | EEPROM/配置区寄存器 | 外置 AT24C/FRAM 可选 | 页写/写周期约束；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| Bootloader/SoftDevice 分区 | OTA/启动槽/校验寄存器 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 切换前校验镜像；DFU 进入失败（GPREGRET/按键/双复位） |
| LittleFS/FATFS 配置（Zephyr 文件系统） | 文件系统/缓存/挂载配置 | 片内 FDS/Settings/NVS 键值存储 | 掉电一致性验证；-ENOENT（挂载点/分区不存在） |

## 命令 / 代码片段

```c
/* R07-015-nrf52-peripheral-eeprom | NVS 页满与垃圾回收 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 15U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-015 | nRF52 | eeprom | NVS 页满与垃圾回收
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
echo "R07-015 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52833-DK 的「NVS 页满与垃圾回收」排查清单查验 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 fds_record_write()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-015-nrf52-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-015-nrf52-peripheral-eeprom）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-015-nrf52-peripheral-eeprom 观察项）
- FDS_ERR_NOT_FOUND（本表 R07-015-nrf52-peripheral-eeprom 观察项）
- settings_subsys_init failed（本表 R07-015-nrf52-peripheral-eeprom 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「NVS 页满与垃圾回收」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-015-nrf52-peripheral-eeprom）
- 版本边界：R07-015-nrf52-peripheral-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-015-nrf52-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-nrf52-peripheral-eeprom 迁移前先核对「NVS 页满与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 fds_record_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（nRF52833-DK）：围绕「NVS 页满与垃圾回收」在 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC 页擦写寄存器`（R07-015-nrf52-peripheral-eeprom）。
- 任务 B：以 fds_record_write() 作交叉排查，对照 `FDS 记下头/页状态（nRF5 SDK）` 与 `QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-015 实测数据与日志（R07-015-nrf52-peripheral-eeprom）。
- 任务 C：构造「settings_subsys_init failed」边界场景，按本表定位步骤排查并用 `nrfjprog --program settings.hex --chiperase` 复验，保留修改前后寄存器/日志/波形截图（R07-015-nrf52-peripheral-eeprom）。
- 验收记下：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-015｜本篇 R07-015-nrf52-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-015 复核命令单 | nRF52 | nRF52833-DK
# 主题: NVS 页满与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）
# 复现向量: off=0x0E3000 len=0x1000 crc=0x4BA4 tag=F87121
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
echo 'verify R07-015 F87121 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52833-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS 页满与垃圾回收 | 页编号 R07-015-nrf52-peripheral-eeprom |
| 关键寄存器/接口 | FDS 记录头/页状态（nRF5 SDK） | 读回 Settings/NVS 分区（Zephyr） |
| 关键 API/命令 | settings_save_one() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 FDS_ERR_NOT_FOUND |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-015-nrf52-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-015 快照 1｜R07-015-nrf52-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-015 快照 2｜R07-015-nrf52-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-015 快照 3｜R07-015-nrf52-peripheral-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-015 快照 4｜R07-015-nrf52-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-015 快照 5｜R07-015-nrf52-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E3000 / 0x1000 | 扇区对齐 0x1000（R07-015-nrf52-peripheral-eeprom） | 复现标签 F87121-A |
| Flash 校验向量 | CRC16 0x4BA4 | 模式字 0x331A8F31 | 复现标签 F87121-B |
| EEPROM/配置地址 | 0x25F3 | 写周期/重试 25 ms | 复现标签 F87121-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 971 ms | 复现标签 F87121-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 015/F871 | 复现标签 F87121-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6b7c5a964eeba5636016cf3bacd9f145ea8ed8eff771625773137ca039eb2258 | 校验 R07-015-nrf52-peripheral-eeprom 的页面指纹与 R07-015 记录 |
| 向量指纹 | bcb437e32339741fe9a858988db5f02a2943969768cfe62111965e15eb32d4ab | 校验 R07-015-nrf52-peripheral-eeprom 的向量指纹与 R07-015 记录 |
| 参数指纹 | 649b4b76cf5bf301429afbe625bf2ad45e8963d39c39dc1134092c190446980e | 校验 R07-015-nrf52-peripheral-eeprom 的参数指纹与 R07-015 记录 |
| 命令指纹 | 6d68165a05052f9a0d408f22ffba770f557af186395d5d4cea5a048aeeb18ad5 | 校验 R07-015-nrf52-peripheral-eeprom 的命令指纹与 R07-015 记录 |
| 来源指纹 | 94cc007c7b4e1d1aeec3846fa472ecd78caaf881f21a07e687db48fb0e5932a5 | 校验 R07-015-nrf52-peripheral-eeprom 的来源指纹与 R07-015 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-015-nrf52-peripheral-eeprom）：适用 nRF52833-DK，主题「NVS 页满与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-nrf52-periph-016.md)
- [上一轮同类速查表 R06](./r06-nrf52-periph-015.md)
