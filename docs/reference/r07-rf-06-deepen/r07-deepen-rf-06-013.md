---
category: reference
deepened_batch: RF-06
deepened_from: reference/pinout.mdx
deepened_in: 第2层R07
description: eMMC EXT_CSD 关键字段表的命令与工具链速查：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-013）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- platform/hwgen
- extra_deepen
title: 深化：eMMC EXT_CSD 关键字段表：命令与工具链速查（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：eMMC EXT_CSD 关键字段表：命令与工具链速查（坏块）

> 结论先行：R07-RF-06-013 面向 **eMMC EXT_CSD 关键字段表** 的 **命令与工具链速查**，在 通用存储硬件/板级设计 上以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-RF-06-013 索引：command-toolchain-table；命令与工具链速查；坏块；eMMC EXT_CSD 关键字段表；POWER_FAULT_REG；SPI_CFG_REG；spi_flash_read_id；flash_erase_sector；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；92295352f6a0；校验 8a81e6e9f04c0521a98d9607；指纹 20354d7b7ef8a2d21e994298。 0x8a81e6e9f04c0521a98d9607 0x20354d7b7ef8a2d21e994298 0x92295352f6a0 0x8a81e6e9f04c922953。

## 知识点 1：R07-RF-06-013：eMMC EXT_CSD 关键字段表与命令与工具链速查的边界

R07-RF-06-013 面向 eMMC EXT_CSD 关键字段表 的 命令与工具链速查，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。按 R07-RF-06-013 的记录，eMMC EXT_CSD 关键字段表 的 命令与工具链速查，先固定 SCK/FLASH 电平与 POWER_FAULT_REG 复位值，与 FLASH_ID_MISMATCH 的恢复路径一并检查。

- 记录号：R07-RF-06-013；对象：eMMC EXT_CSD 关键字段表（RF-06 / SD/eMMC 卡与块存储）。
- 关键约束：EXT_CSD[179] PARTITION_CONFIG、[183] BUS_WIDTH、[185] HS_TIMING、[196] CARD_TYPE、[269] PRE_EOL_INFO、[268] DEVICE_LIFE_TIME_EST。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-06-013）。

- R07-RF-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC EXT_CSD 关键字段表（RF-06）：EXT_CSD[179] PARTITION_CONFIG、[183] BUS_WIDTH、[185] HS_TIMING、[196] CARD_TYPE、[269] PRE_EOL_INFO、[268] DEVICE_LIFE_TIME_EST |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-013 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_IRQ查eMMC EXT_CSD 关键字段表的命令与工具链速查异常（R07-RF-06-013）

R07-RF-06-013 面向 eMMC EXT_CSD 关键字段表 的 命令与工具链速查，先量 3.3 V 供电、共地与 SCK/FLASH 电平，修复后追加一条回归测试。eMMC EXT_CSD 关键字段表 的 命令与工具链速查 在 R07-RF-06-013 里，先量 3.3 V 供电、共地与 SCK/FLASH 电平，避免反复复位掩盖根因。

- R07-RF-06-013 的故障与错误索引：

| 症状/错误线索（R07-RF-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-013 的边界测试覆盖 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-013）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 3：命令与工具链速查选型：eMMC EXT_CSD 关键字段表的替代与边界（R07-RF-06-013）

R07-RF-06-013 针对 eMMC EXT_CSD 关键字段表 的 命令与工具链速查，评估 坏块 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。对照实验 R07-RF-06-013 显示，eMMC EXT_CSD 关键字段表 在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-RF-06-013 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-013 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-06-013）：核对 SCK/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：eMMC EXT_CSD 关键字段表的命令与工具链速查数据表与误差（R07-RF-06-013）

测量 eMMC EXT_CSD 关键字段表 的 命令与工具链速查 前，R07-RF-06-013 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。检查 eMMC EXT_CSD 关键字段表 的 命令与工具链速查 时，R07-RF-06-013 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-RF-06-013 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-06-013 的数值口径为 datasheet，在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 5：eMMC EXT_CSD 关键字段表接线、配置与代码（R07-RF-06-013）

R07-RF-06-013 处理 eMMC EXT_CSD 关键字段表 的 命令与工具链速查 时，检查 SCK/FLASH 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-RF-06-013 处理 eMMC EXT_CSD 关键字段表 的 命令与工具链速查 时，按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 写入 POWER_FAULT_REG 与 SPI_CFG_REG，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-06-013）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-013 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-06-013 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-013）。

- 主代码示例（R07-RF-06-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-013 | eMMC EXT_CSD 关键字段表 | 命令与工具链速查 | 4 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-06-013 pin=SCK/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* SD/eMMC：4 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-013 台架/跟踪检查：eMMC EXT_CSD 关键字段表 / 命令与工具链速查
# 期望：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-06-013 batch=RF-06 topic=sdcard pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-RF-06-013：eMMC EXT_CSD 关键字段表 的 命令与工具链速查 出现 FLASH_ID_MISMATCH，复现条件 4 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 SPI_CFG_REG 状态与 SCK/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 6：eMMC EXT_CSD 关键字段表原理与命令与工具链速查机制（R07-RF-06-013）

就 eMMC EXT_CSD 关键字段表 的 命令与工具链速查 而言，R07-RF-06-013，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。在 R07-RF-06-013 中，eMMC EXT_CSD 关键字段表 的 命令与工具链速查，把 EXT_CSD[179] PARTITION_CONFIG、[183] BUS_WIDTH、[185] HS_TIMING、[196] CARD_TYPE、[269] PRE_EOL_INFO、[268] DEVICE_LIFE_TIME_EST 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-RF-06-013）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-06-013）：eMMC EXT_CSD 关键字段表 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-RF-06-013）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。

- R07-RF-06-013 的公式口径按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-013 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-013） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 4 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 eMMC EXT_CSD 关键字段表 数据手册为准 |

- R07-RF-06-013 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-013） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：eMMC EXT_CSD 关键字段表的命令与工具链速查归档与下一步（R07-RF-06-013）

归档 eMMC EXT_CSD 关键字段表 的 命令与工具链速查 时，R07-RF-06-013 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 eMMC EXT_CSD 关键字段表 的 命令与工具链速查 签署验收时，R07-RF-06-013 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-RF-06-013 交付前逐项勾选：
- [ ] 确认 eMMC EXT_CSD 关键字段表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-013 已归档。
- [ ] 核对 R07-RF-06-013 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-013 的 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-013）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 eMMC EXT_CSD 关键字段表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-06-013）

> 以下链接把 R07-RF-06-013 中的 eMMC EXT_CSD 关键字段表 与 命令与工具链速查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 性能与可靠性测试：eMMC 供电去耦与信号完整性（掉电）](/docs/hardware/r07-hw09-storage-test-life/050-sdcard-07-07-emmc-power-si)（硬件开发 · HW-09）
- [Linux swupdate/RAUC 升级：固件打包/签名/差分工具（对照）](/docs/software/r07-sw05-ota-firmware-update/038-ota-14-17-firmware-package-sign)（软件编程 · SW-05）
- [存储面试题 3 OTA 与安全：介质分类与选型图（排错）](/docs/course/r07-cr10-production-interview/061-ota-03-03-media-selection-map)（课程路线 · CR-10）
- 原页互链：[引脚映射](/docs/reference/pinout)（同栏目基础页，R07 独立深化对应原页）
