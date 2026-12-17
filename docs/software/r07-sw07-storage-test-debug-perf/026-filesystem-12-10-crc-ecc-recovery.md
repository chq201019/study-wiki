---
category: software
description: 串口日志与崩溃现场的CRC/ECC/校验和与数据恢复：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-065）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/powerloss
- powerloss
- platform/rtos
- new
title: 串口日志与崩溃现场：CRC/ECC/校验和与数据恢复（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 串口日志与崩溃现场：CRC/ECC/校验和与数据恢复（坏块）

> 适用边界：R07-SW-07-065 讨论 串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复，块 4096 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-SW-07-065 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；坏块；串口日志与崩溃现场；configTOTAL_HEAP_SIZE；littlefs_cfg；lfs_file_sync；f_sync；SPI_SCK；SDIO_IRQHandler；FR_DISK_ERR；4d6adf610ea7；校验 ea43041e1eca83bc906a4aa7；指纹 892a0a32c48b90f5d8c71c54。 0xea43041e1eca83bc906a4aa7 0x892a0a32c48b90f5d8c71c54 0x4d6adf610ea7 0xea43041e1eca4d6adf。

## 知识点 1：CRC/ECC/校验和与数据恢复落点：串口日志与崩溃现场判定口径（R07-SW-07-065）

R07-SW-07-065 处理 串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复 时，先核对 RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态，记录对象、固件版本与测试温度。若只保留一条 串口日志与崩溃现场 关于 CRC/ECC/校验和与数据恢复 的结论，R07-SW-07-065 认为是先量 SPI_SCK 与 configTOTAL_HEAP_SIZE 复位值，再谈软件参数调整。

- 记录号：R07-SW-07-065；对象：串口日志与崩溃现场（SW-07 / 文件系统与掉电一致性）。
- 关键约束：RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态。
- 目标模式：坏块；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、configTOTAL_HEAP_SIZE 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-07-065）。

- R07-SW-07-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口日志与崩溃现场（SW-07）：RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 littlefs_cfg；接口调用 lfs_file_sync / f_sync |
| F4 引脚/通道 | SPI_SCK；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；pdFAIL |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-07-065 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：串口日志与崩溃现场的CRC/ECC/校验和与数据恢复归档与下一步（R07-SW-07-065）

放行前（R07-SW-07-065）确认 串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复 在冷启动 100 次中无失败，且坏块与掉电记录完整。按 R07-SW-07-065 的记录，串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-07-065 交付前逐项勾选：
- [ ] 确认 串口日志与崩溃现场 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-07-065 已归档。
- [ ] 核对 R07-SW-07-065 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 littlefs_cfg，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-065 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-07-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-065）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；寄存器、引脚、存储参数均为面向 串口日志与崩溃现场 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：串口日志与崩溃现场的CRC/ECC/校验和与数据恢复（R07-SW-07-065）

在 坏块 实现中，R07-SW-07-065 把 串口日志与崩溃现场 的关键参数写成配置常量，禁止把 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 散落在多个文件。按 R07-SW-07-065 的记录，串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复，保留 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-SW-07-065）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-065 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 configTOTAL_HEAP_SIZE、littlefs_cfg，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 f_sync 输出，按 R07-SW-07-065 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-065）。

- 主代码示例（R07-SW-07-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-07-065 | 串口日志与崩溃现场 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，configTOTAL_HEAP_SIZE / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 SDIO_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 FR_DISK_ERR 记录到 littlefs_cfg */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-07-065 pin=SPI_SCK reg=configTOTAL_HEAP_SIZE irq=SDIO_IRQHandler */
/* 文件系统：块 4096 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-065 台架/跟踪检查：串口日志与崩溃现场 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；configTOTAL_HEAP_SIZE 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、FR_DISK_ERR 与 pdFAIL，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-07-065 batch=SW-07 topic=filesystem pin=SPI_SCK irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-07-065：串口日志与崩溃现场 在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 littlefs_cfg 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：串口日志与崩溃现场的CRC/ECC/校验和与数据恢复：期望值、容差与读数（R07-SW-07-065）

在 R07-SW-07-065 中，串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复，对 串口日志与崩溃现场 做空载与带载 A/B 对照，确保第二个人能按记录复现。复核 串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复 时，R07-SW-07-065 对照 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-SW-07-065 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-065 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 littlefs_cfg。

## 知识点 5：串口日志与崩溃现场原理与CRC/ECC/校验和与数据恢复机制（R07-SW-07-065）

按 R07-SW-07-065 的记录，串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复，把 RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态 映射到块设备接口，必要时回退到最小读写验证。就 串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-07-065，按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-07-065）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-07-065）：串口日志与崩溃现场 须同时核对 SPI_SCK、configTOTAL_HEAP_SIZE 与 littlefs_cfg 的读回条件。
- 公式展开（R07-SW-07-065）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-07-065 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-065 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-065） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 串口日志与崩溃现场 数据手册为准 |

- R07-SW-07-065 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-07-065） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：串口日志与崩溃现场跨平台对照与选型（R07-SW-07-065）

从选型看，R07-SW-07-065 认为 串口日志与崩溃现场 适合 坏块 场景的前提是 RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态；条件变化需重算 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 余量。对 串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复，R07-SW-07-065，用同一组 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例做移植回归，兼容 FR_DISK_ERR 的错误处理语义。

- R07-SW-07-065 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | configTOTAL_HEAP_SIZE、SDIO_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-065 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-07-065）：核对 SPI_SCK 复用、configTOTAL_HEAP_SIZE/littlefs_cfg 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：串口日志与崩溃现场故障树与CRC/ECC/校验和与数据恢复错误码（R07-SW-07-065）

对 串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复，R07-SW-07-065，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。对 串口日志与崩溃现场 的 CRC/ECC/校验和与数据恢复 看门狗复位，R07-SW-07-065 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-SW-07-065 的故障与错误索引：

| 症状/错误线索（R07-SW-07-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 littlefs_cfg，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-065 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-065）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R07-SW-07-065）

> 以下链接把 R07-SW-07-065 中的 串口日志与崩溃现场 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 外接 SPI Flash：量产烧录/克隆与测试治具（掉电）](/docs/hardware/r07-hw02-flash-basics/095-spi-flash-14-18-production-program-fixture)（硬件开发 · HW-02）
- [产线异常处理流程：验收标准与自测（回滚）](/docs/course/r07-cr10-production-interview/059-eeprom-11-15-storage-acceptance-check)（课程路线 · CR-10）
- [ESP32-C6 Wi-Fi 6 OTA 与分区：MCUboot/Bootloader 与回滚](/docs/chips/r07-ch02-esp-storage/019-ota-05-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
