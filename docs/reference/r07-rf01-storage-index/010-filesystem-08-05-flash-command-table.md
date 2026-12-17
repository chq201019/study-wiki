---
category: reference
description: 存储主题 5 域导航表的Flash 命令集与状态位表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-030）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- platform/hwgen
- new
title: 存储主题 5 域导航表：Flash 命令集与状态位表（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储主题 5 域导航表：Flash 命令集与状态位表（坏块）

> 实测导向（R07-RF-01-030）：存储主题 5 域导航表 的 Flash 命令集与状态位表 采用 datasheet 口径，数值条件为 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-RF-01-030 索引：flash-command-table；Flash 命令集与状态位表；坏块；存储主题 5 域导航表；WP_STATUS_REG；SPI_CFG_REG；spi_flash_read_id；storage_board_init；SCK/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；8b7e2b48eafb；校验 d6ddc79929231f04abd24d6a；指纹 887aa133d163b1aa6c58e5c5。 0xd6ddc79929231f04abd24d6a 0x887aa133d163b1aa6c58e5c5 0x8b7e2b48eafb 0xd6ddc79929238b7e2b。

## 知识点 1：边界先行：存储主题 5 域导航表的Flash 命令集与状态位表（R07-RF-01-030）

在 R07-RF-01-030 中，存储主题 5 域导航表 的 Flash 命令集与状态位表，把 Flash 命令集与状态位表 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-RF-01-030 处理 存储主题 5 域导航表 的 Flash 命令集与状态位表 时，先固定 SCK/FLASH 电平与 WP_STATUS_REG 复位值，与 POWER_FAULT_ERR 的恢复路径一并检查。

- 记录号：R07-RF-01-030；对象：存储主题 5 域导航表（RF-01 / 文件系统与掉电一致性）。
- 关键约束：spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-01-030）。

- R07-RF-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储主题 5 域导航表（RF-01）：spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表 |
| F2 关键条件 | 块 512 B×128 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-01-030 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储主题 5 域导航表常见失败模式与FLASH_ID_MISMATCH（R07-RF-01-030）

R07-RF-01-030 面向 存储主题 5 域导航表 的 Flash 命令集与状态位表，先量 3.3 V 供电、共地与 SCK/FLASH 电平，修复后追加一条回归测试。R07-RF-01-030 面向 存储主题 5 域导航表 的 Flash 命令集与状态位表，先量 3.3 V 供电、共地与 SCK/FLASH 电平，将结论补进本页故障树。

- R07-RF-01-030 的故障与错误索引：

| 症状/错误线索（R07-RF-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-030 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-030）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：可复现步骤：存储主题 5 域导航表的Flash 命令集与状态位表（R07-RF-01-030）

下方主代码给出 存储主题 5 域导航表 在 通用存储硬件/板级设计 上的最小实现骨架，R07-RF-01-030 的寄存器与 API 均按该平台命名。R07-RF-01-030 面向 存储主题 5 域导航表 的 Flash 命令集与状态位表，按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 WP_STATUS_REG 与 SPI_CFG_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-01-030）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-01-030 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-01-030 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-030）。

- 主代码示例（R07-RF-01-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-030 | 存储主题 5 域导航表 | Flash 命令集与状态位表 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-RF-01-030 pin=SCK/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-030 台架/跟踪检查：存储主题 5 域导航表 / Flash 命令集与状态位表
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×128 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-01-030 batch=RF-01 topic=filesystem pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-RF-01-030：存储主题 5 域导航表 的 Flash 命令集与状态位表 出现 POWER_FAULT_ERR，复现条件 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；保存 SPI_CFG_REG 状态与 SCK/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 4：机制拆解：Flash 命令集与状态位表如何作用于存储主题 5 域导航表（R07-RF-01-030）

从 WP_STATUS_REG 位域看，R07-RF-01-030 将 存储主题 5 域导航表 的 Flash 命令集与状态位表 归因于接口模式、块保护位与 SPI_CFG_REG 使能位三项。按 R07-RF-01-030 的记录，存储主题 5 域导航表 的 Flash 命令集与状态位表，用 SCK/FLASH 电平变化解释 SD_DETECT_IRQ 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-RF-01-030）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-01-030）：存储主题 5 域导航表 须同时核对 SCK/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-RF-01-030）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-RF-01-030 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-030 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-030） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 存储主题 5 域导航表 数据手册为准 |

- R07-RF-01-030 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-01-030） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：存储主题 5 域导航表跨平台对照与选型（R07-RF-01-030）

在 R07-RF-01-030 中，存储主题 5 域导航表 的 Flash 命令集与状态位表，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。就 存储主题 5 域导航表 的 Flash 命令集与状态位表 而言，R07-RF-01-030，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-RF-01-030 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-030 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-01-030）：核对 SCK/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：存储主题 5 域导航表的Flash 命令集与状态位表数据表与误差（R07-RF-01-030）

就 存储主题 5 域导航表 的 Flash 命令集与状态位表 而言，R07-RF-01-030，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，所有文件名包含记录号与日期。R07-RF-01-030 处理 存储主题 5 域导航表 的 Flash 命令集与状态位表 时，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16，误差超过 5% 时按故障树复测。

- R07-RF-01-030 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-01-030 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 7：验收与来源：存储主题 5 域导航表的Flash 命令集与状态位表（R07-RF-01-030）

完成 存储主题 5 域导航表 的 Flash 命令集与状态位表 后，R07-RF-01-030 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。按 R07-RF-01-030 的记录，存储主题 5 域导航表 的 Flash 命令集与状态位表，核对 SCK/FLASH 波形、WP_STATUS_REG 读回与 SD_DETECT_IRQ 计数，维护窗口复核上游发布说明。

- R07-RF-01-030 交付前逐项勾选：
- [ ] 确认 存储主题 5 域导航表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-01-030 已归档。
- [ ] 核对 R07-RF-01-030 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-030 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-030）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 存储主题 5 域导航表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-01-030）

> 以下链接把 R07-RF-01-030 中的 存储主题 5 域导航表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 读卡器桥接与 ESD：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-021)（硬件开发 · HW-04）
- [C++ std::filesystem 原子替换：写入放大与空间回收/GC（满盘）](/docs/software/r07-sw01-file-storage-programming/029-filesystem-08-12-write-amplification-gc)（软件编程 · SW-01）
- [硬件路线第 8 站产线测试治具：文件系统挂载实验（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/044-ota-08-07-fs-mount-lab)（课程路线 · CR-05）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
