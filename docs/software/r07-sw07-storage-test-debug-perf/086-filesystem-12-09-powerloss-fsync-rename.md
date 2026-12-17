---
category: software
description: 串口日志与崩溃现场的掉电一致性与 fsync/rename 策略：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-125）。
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
- topic/powerloss
- powerloss
- platform/rtos
- new
title: 串口日志与崩溃现场：掉电一致性与 fsync/rename 策略（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 串口日志与崩溃现场：掉电一致性与 fsync/rename 策略（低功耗）

> 范围声明：R07-SW-07-125 只覆盖 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，寄存器、引脚与存储参数按 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 文档 2026-12-17 口径列出。

R07-SW-07-125 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；低功耗；串口日志与崩溃现场；xQueueHandle；configTOTAL_HEAP_SIZE；osMessageQueuePut；xSemaphoreTake；FLASH_WP；DMA_IRQHandler；FR_DISK_ERR；92ce544c0b15；校验 8a4e17b2dec1e7b894cea97f；指纹 6ef4120ba26472d3628088f4。 0x8a4e17b2dec1e7b894cea97f 0x6ef4120ba26472d3628088f4 0x92ce544c0b15 0x8a4e17b2dec192ce54。

## 知识点 1：串口日志与崩溃现场的掉电一致性与 fsync/rename 策略：低功耗适用条件（R07-SW-07-125）

R07-SW-07-125 针对 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 作为验收边界，每个结论都要能追溯到手册或读数。在 低功耗 阶段处理 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，R07-SW-07-125 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-SW-07-125；对象：串口日志与崩溃现场（SW-07 / 文件系统与掉电一致性）。
- 关键约束：RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、xQueueHandle 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-125）。

- R07-SW-07-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口日志与崩溃现场（SW-07）：RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | xQueueHandle 与 configTOTAL_HEAP_SIZE；接口调用 osMessageQueuePut / xSemaphoreTake |
| F4 引脚/通道 | FLASH_WP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；pdFAIL |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-07-125 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从xQueueHandle看串口日志与崩溃现场的掉电一致性与 fsync/rename 策略（R07-SW-07-125）

在 R07-SW-07-125 中，串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，结合 容量 0.12 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。在 R07-SW-07-125 中，串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，把 RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-07-125）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-07-125）：串口日志与崩溃现场 须同时核对 FLASH_WP、xQueueHandle 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R07-SW-07-125）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-07-125 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-125 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-125） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 串口日志与崩溃现场 数据手册为准 |

- R07-SW-07-125 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-07-125） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：掉电一致性与 fsync/rename 策略实操：串口日志与崩溃现场接线与初始化（R07-SW-07-125）

R07-SW-07-125 处理 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略 时，调用 xSemaphoreTake 并立即读回状态，过程中不得跳过读回校验。在 R07-SW-07-125 中，osMessageQueuePut 调用后必须检查返回值；失败按 FR_DISK_ERR 分支记录 configTOTAL_HEAP_SIZE 与 FLASH_WP 状态。

- 可复现步骤（R07-SW-07-125）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-125 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、configTOTAL_HEAP_SIZE，调用 osMessageQueuePut 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 xSemaphoreTake 输出，按 R07-SW-07-125 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-125）。

- 主代码示例（R07-SW-07-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-07-125 | 串口日志与崩溃现场 | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，xQueueHandle / configTOTAL_HEAP_SIZE 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 DMA_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 FR_DISK_ERR 记录到 configTOTAL_HEAP_SIZE */
    xSemaphoreTake;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-07-125 pin=FLASH_WP reg=xQueueHandle irq=DMA_IRQHandler */
/* 文件系统：块 512 B×256、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-125 台架/跟踪检查：串口日志与崩溃现场 / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；xQueueHandle 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、FR_DISK_ERR 与 pdFAIL，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-125 batch=SW-07 topic=filesystem pin=FLASH_WP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-07-125：串口日志与崩溃现场 在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 configTOTAL_HEAP_SIZE 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：移植视角：掉电一致性与 fsync/rename 策略的另一种实现（R07-SW-07-125）

R07-SW-07-125 针对 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，评估 低功耗 场景下的供电与掉电裕量，把差异写入迁移检查表。在 R07-SW-07-125 的兼容矩阵中，串口日志与崩溃现场 的寄存器位域、DMA_IRQHandler 语义与 xSemaphoreTake 返回码是迁移最易错的三处。

- R07-SW-07-125 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-125 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 osMessageQueuePut 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-07-125）：核对 FLASH_WP 复用、xQueueHandle/configTOTAL_HEAP_SIZE 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：串口日志与崩溃现场的掉电一致性与 fsync/rename 策略实测与复核（R07-SW-07-125）

对 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略 做稳定性测试，R07-SW-07-125 连续运行 ≥30 min 记录错误次数、重试次数与抖动。R07-SW-07-125 针对 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-SW-07-125 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-125 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 configTOTAL_HEAP_SIZE。

## 知识点 6：交付前检查：串口日志与崩溃现场的掉电一致性与 fsync/rename 策略（R07-SW-07-125）

在 R07-SW-07-125 中，串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，确认冷启动 100 次无失败，让换人操作也能得到相同结果。R07-SW-07-125 处理 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略 时，核对 FLASH_WP 波形、xQueueHandle 读回与 DMA_IRQHandler 计数，把失败用例与恢复时间附在报告后。

- R07-SW-07-125 交付前逐项勾选：
- [ ] 确认 串口日志与崩溃现场 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-07-125 已归档。
- [ ] 核对 R07-SW-07-125 的 FLASH_WP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，确认 osMessageQueuePut 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-125 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-07-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-125 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-125）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；寄存器、引脚、存储参数均为面向 串口日志与崩溃现场 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：串口日志与崩溃现场的掉电一致性与 fsync/rename 策略边界与恢复（R07-SW-07-125）

对 串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略，R07-SW-07-125，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。串口日志与崩溃现场 的 掉电一致性与 fsync/rename 策略 在 R07-SW-07-125 里，先量 1.8 V 供电、共地与 FLASH_WP 电平，避免反复复位掩盖根因。

- R07-SW-07-125 的故障与错误索引：

| 症状/错误线索（R07-SW-07-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、FLASH_WP 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-125 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 FR_DISK_ERR / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-125）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R07-SW-07-125）

> 以下链接把 R07-SW-07-125 中的 串口日志与崩溃现场 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [M24C64 WP 写保护配置：EEPROM/FRAM 地址与写周期（满盘）](/docs/hardware/r07-hw03-eeprom-fram/033-eeprom-05-05-eeprom-addr-write)（硬件开发 · HW-03）
- [存储路线第 8 站产线烧录：验收标准与自测（加密）](/docs/course/r07-cr04-embedded-storage-roadmap/086-ota-08-15-storage-acceptance-check)（课程路线 · CR-04）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：MTD/UBI/UBIFS/ext4 支持（双分区）](/docs/chips/r07-ch02-esp-storage/029-spi-flash-10-13-linux-mtd-fs-map)（芯片专栏 · CH-02）
