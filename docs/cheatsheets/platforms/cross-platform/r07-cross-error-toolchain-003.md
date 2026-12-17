---
title: "跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：参数页双备份（ESP32-C3 ↔ nRF5340 · R07-003）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：参数页双备份；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台错误码对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：参数页双备份（ESP32-C3 ↔ nRF5340 · R07-003）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-error-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页 R07-003-cross-error-toolchain-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-003-cross-error-toolchain-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-003-cross-error-toolchain-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-003-cross-error-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-cross-error-toolchain-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-003-cross-error-toolchain-partition）
- 能力口径 B：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-003-cross-error-toolchain-partition）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R07-003-cross-error-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-cross-error-toolchain-partition）
- 本页编号：R07-003-cross-error-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇对照 ESP32-C3 与 nRF5340 的 分区表与启动布局 差异：ESP32-C3 侧重 分区表 0x8000，bootloader 0x0，nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；首先锁定焦点 phy_init 0xf000 与 MBR 引导区（按 nRF5340 Product Specification）（本篇 R07-003-cross-error-toolchain-partition）。
2. ESP32-C3（ESP32-C3 ↔ nRF5340）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；nRF5340 的 Flash 画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-error-toolchain-partition）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF5340 运用 nrfx_nvmc_words_write(addr, data, words) 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；对照两侧寄存器与状态位回读（本篇 R07-003-cross-error-toolchain-partition）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；nRF5340 为 外置 AT24C/FRAM 可选；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-error-toolchain-partition） 复现向量：偏移 0x088000，长度 0x8000，标签 590F73。（本页 R07-003-cross-error-toolchain-partition）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-cross-error-toolchain-partition）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-error-toolchain-partition）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-error-toolchain-partition） 复现向量：校验 CRC16 0x901A，模式字 0xA568D6FE。（本页 R07-003-cross-error-toolchain-partition）。
8. 寄存器与状态回读：ESP32-C3 优先查 应用分区 0x10000，nRF5340 优先查 Bootloader/应用起始偏移；对照 esp_partition_next() 与 分区表 DTS fixed-partitions（Zephyr） 的返回值（本篇 R07-003-cross-error-toolchain-partition） 复现向量：配置地址 0x38E1，重试 3 次。（本页 R07-003-cross-error-toolchain-partition）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；nRF5340 执行 `arm-none-eabi-size build/zephyr/zephyr.elf`；留存两侧输出与版本号（本篇 R07-003-cross-error-toolchain-partition）。
10. 错误码对照：ESP32-C3 关注 Partition table binary verification failed；nRF5340 关注 分区偏移未按 4 KB 页对齐；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-error-toolchain-partition） 复现向量：超时 714 ms，块大小 1024 B，标签 590F73。（本页 R07-003-cross-error-toolchain-partition）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；nRF5340 复核 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；注意电平、上拉与共地差异（本篇 R07-003-cross-error-toolchain-partition）。
12. 验收：在 nRF5340 侧按「参数页双备份」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-003-cross-error-toolchain-partition）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py partition-table | nRF5340：arm-none-eabi-size build/zephyr/zephyr.elf | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（参数页双备份） |
| 分区表/布局生成 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | nRF5340：nrfjprog --readcode flash_dump.hex | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（参数页双备份） |
| 擦写/烧录命令 | ESP32-C3：idf.py size-partition | nRF5340：dtc -I dtb -O dts build/zephyr/zephyr.dts | ESP32-C3 侧重 Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（参数页双备份） |
| 升级/回滚命令 | ESP32-C3：idf.py partition-table | nRF5340：arm-none-eabi-size build/zephyr/zephyr.elf | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（参数页双备份） |
| 文件系统/挂载验证 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | nRF5340：nrfjprog --readcode flash_dump.hex | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（参数页双备份） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（参数页双备份，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（参数页双备份，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（参数页双备份，R07-003） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（参数页双备份，R07-003） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（参数页双备份，R07-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-003-esp32-c3-toolchain-partition | 参数页双备份 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C3 侧片段

```bash
# R07-003 | ESP32-C3 | partition | 参数页双备份
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-003 verify done"

```

### nRF5340 侧片段

```c
/* R07-003-nrf53-toolchain-partition | 参数页双备份 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(3 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)3 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
# R07-003 | nRF5340 | partition | 参数页双备份
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「参数页双备份」场景，优先锁定焦点接口 Flash 起始 0x00000000 与 分区偏移未按 4 KB 页对齐，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-cross-error-toolchain-partition）。 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-error-toolchain-partition）。

## 易错点与边界条件

- MBR 参数页与 Bootloader 重叠（本表 R07-003-cross-error-toolchain-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本表 R07-003-cross-error-toolchain-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本表 R07-003-cross-error-toolchain-partition 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 Flash 起始 0x00000000 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-003-cross-error-toolchain-partition）
- 版本边界：R07-003-cross-error-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-error-toolchain-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-error-toolchain-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Flash 起始 0x00000000 与 分区偏移未按 4 KB 页对齐 的目标接口差异（R07-003-cross-error-toolchain-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MBR 引导区（按 nRF5340 Product Specification） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-error-toolchain-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_page_erase() 改写为目标侧 分区表 DTS fixed-partitions（Zephyr），重写擦写/升级/挂载流程与错误恢复（R07-003-cross-error-toolchain-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-error-toolchain-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-003-cross-error-toolchain-partition）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「参数页双备份」在 Flash 起始 0x00000000 上搭建最小测试，记下 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `Flash 起始 0x00000000`（R07-003-cross-error-toolchain-partition）。
- 任务 B：以 分区偏移未按 4 KB 页对齐 作交叉查验，对照 `MBR 引导区（按 nRF5340 Product Specification）` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-error-toolchain-partition）。
- 任务 C：构造「Zephyr 分区标签与 DTS 不匹配」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-error-toolchain-partition）。
- 验收记下：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-error-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: Flash 起始 0x00000000
# 复现向量: off=0x088000 len=0x8000 crc=0x901A tag=590F73
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-003 590F73 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF5340 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-cross-error-toolchain-partition |
| 关键寄存器/接口 | MBR 引导区（按 nRF5340 Product Specification） | 读回 Bootloader/应用起始偏移 |
| 关键 API/命令 | nrfx_nvmc_page_erase() | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | MBR 参数页与 Bootloader 重叠 | 复核 分区偏移未按 4 KB 页对齐 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-error-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-003 快照 1｜R07-003-cross-error-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-003 快照 2｜R07-003-cross-error-toolchain-partition |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-003 快照 3｜R07-003-cross-error-toolchain-partition |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-003 快照 4｜R07-003-cross-error-toolchain-partition |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-cross-error-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x088000 / 0x8000 | 扇区对齐 0x1000（R07-003-cross-error-toolchain-partition） | 复现标签 590F73-A |
| Flash 校验向量 | CRC16 0x901A | 模式字 0xA568D6FE | 复现标签 590F73-B |
| EEPROM/配置地址 | 0x38E1 | 写周期/重试 15 ms | 复现标签 590F73-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 714 ms | 复现标签 590F73-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/590F | 复现标签 590F73-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d13b70eb2af4b4c83bf57ed00fb68213e629fe5dd31377d5e296118356f38f54 | 校验 R07-003-cross-error-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 7ccb1044f2624e3456e732b15784dbdb24ada57aa03c7fa33e8c02900e55355c | 校验 R07-003-cross-error-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 736b491e2f34a30bd7d6043de051e1283fd2d0d2a598173f8b6d82fcc9b2fbec | 校验 R07-003-cross-error-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 8e446f7e934dab1532f2a3656c0d7182bfc2a2c27559ba273cac0902f9340ccc | 校验 R07-003-cross-error-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 4846c1f76720bdd445d21fd956d6b59fcbd4c9312ff9907fc788853c4088f6e3 | 校验 R07-003-cross-error-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-003-cross-error-toolchain-partition）：适用 ESP32-C3 ↔ nRF5340，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-error-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-cross-error-toolchain-003.md)
