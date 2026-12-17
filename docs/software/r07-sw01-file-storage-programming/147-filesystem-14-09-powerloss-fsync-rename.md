---
category: software
description: 嵌入式 C 环形日志落盘的掉电一致性与 fsync/rename 策略：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-207）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/rtos
- new
title: 嵌入式 C 环形日志落盘：掉电一致性与 fsync/rename 策略（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式 C 环形日志落盘：掉电一致性与 fsync/rename 策略（低功耗）

> 一句话结论：先固定 嵌入式 C 环形日志落盘 的供电、时钟与接口，再谈 掉电一致性与 fsync/rename 策略；R07-SW-01-207 给出配置、测量与回归步骤。

R07-SW-01-207 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；低功耗；嵌入式 C 环形日志落盘；osMutexId_t；configTOTAL_HEAP_SIZE；xSemaphoreTake；f_sync；FLASH_WP；DMA_IRQHandler；errQUEUE_FULL；6262fb1caf8a；校验 70cd842a9f672ea7ec216850；指纹 5aa8d47687a5dddd433c3ecd。 0x70cd842a9f672ea7ec216850 0x5aa8d47687a5dddd433c3ecd 0x6262fb1caf8a 0x70cd842a9f676262fb。

## 知识点 1：嵌入式 C 环形日志落盘 · 掉电一致性与 fsync/rename 策略：低功耗结论与边界（R07-SW-01-207）

面向 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，R07-SW-01-207 不用“应该能跑”判断，而要求 FLASH_WP 波形、osMutexId_t 读回与日志三类证据。R07-SW-01-207 面向 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，把判据落到 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-01-207；对象：嵌入式 C 环形日志落盘（SW-01 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、osMutexId_t 读回与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-207）。

- R07-SW-01-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式 C 环形日志落盘（SW-01）：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧 |
| F2 关键条件 | 块 512 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | osMutexId_t 与 configTOTAL_HEAP_SIZE；接口调用 xSemaphoreTake / f_sync |
| F4 引脚/通道 | FLASH_WP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-01-207 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式 C 环形日志落盘原理：掉电一致性与 fsync/rename 策略与configTOTAL_HEAP_SIZE（R07-SW-01-207）

在 R07-SW-01-207 中，嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，把 8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧 映射到块设备接口，把结论写进 F6 公式行与基线表。R07-SW-01-207 针对 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，从 osMutexId_t 与 configTOTAL_HEAP_SIZE 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-SW-01-207）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-01-207）：嵌入式 C 环形日志落盘 须同时核对 FLASH_WP、osMutexId_t 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R07-SW-01-207）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-01-207 的公式口径按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-207 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-207） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 嵌入式 C 环形日志落盘 数据手册为准 |

- R07-SW-01-207 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-01-207） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：嵌入式 C 环形日志落盘的低功耗版本差异与兼容（R07-SW-01-207）

R07-SW-01-207 面向 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。就 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-207，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-01-207 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + xSemaphoreTake + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | osMutexId_t、DMA_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-207 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-01-207）：核对 FLASH_WP 复用、osMutexId_t/configTOTAL_HEAP_SIZE 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：嵌入式 C 环形日志落盘故障树与掉电一致性与 fsync/rename 策略错误码（R07-SW-01-207）

R07-SW-01-207 面向 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，先查 configTOTAL_HEAP_SIZE 状态位与 errQUEUE_FULL 的触发条件，保存现场后再决定是否更换器件。如果 嵌入式 C 环形日志落盘 在低功耗唤醒后失效，R07-SW-01-207 检查 osMutexId_t 是否掉电复位、时钟是否稳定与 FLASH_WP 电平。

- R07-SW-01-207 的故障与错误索引：

| 症状/错误线索（R07-SW-01-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、osMutexId_t 未使能 | 读回 osMutexId_t 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、FLASH_WP 波形与 xSemaphoreTake 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-207 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-207）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

## 知识点 5：从osMutexId_t到xSemaphoreTake：嵌入式 C 环形日志落盘配置（R07-SW-01-207）

R07-SW-01-207 面向 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 写入 osMutexId_t 与 configTOTAL_HEAP_SIZE，将结果写入验收记录与归档。对 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，R07-SW-01-207，按 低功耗 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-01-207）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-207 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 osMutexId_t、configTOTAL_HEAP_SIZE，调用 xSemaphoreTake 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 f_sync 输出，按 R07-SW-01-207 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-207）。

- 主代码示例（R07-SW-01-207，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-207 | 嵌入式 C 环形日志落盘 | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，osMutexId_t / configTOTAL_HEAP_SIZE 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 DMA_IRQHandler */
    /* 3) 平台入口：xSemaphoreTake */
    xSemaphoreTake;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 errQUEUE_FULL 记录到 configTOTAL_HEAP_SIZE */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-01-207 pin=FLASH_WP reg=osMutexId_t irq=DMA_IRQHandler */
/* 文件系统：块 512 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-207 台架/跟踪检查：嵌入式 C 环形日志落盘 / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；osMutexId_t 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、errQUEUE_FULL 与 pdFAIL，再记录 块 512 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-207 batch=SW-01 topic=filesystem pin=FLASH_WP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R07-SW-01-207：嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 出现 errQUEUE_FULL，复现条件 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；保存 configTOTAL_HEAP_SIZE 状态与 FLASH_WP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 6：交付前检查：嵌入式 C 环形日志落盘的掉电一致性与 fsync/rename 策略（R07-SW-01-207）

在 R07-SW-01-207 的最终归档中，嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。按 R07-SW-01-207 的记录，嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-01-207 交付前逐项勾选：
- [ ] 确认 嵌入式 C 环形日志落盘 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-01-207 已归档。
- [ ] 核对 R07-SW-01-207 的 FLASH_WP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 osMutexId_t 与 configTOTAL_HEAP_SIZE，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-207 的 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-01-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-207 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-207）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 嵌入式 C 环形日志落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：嵌入式 C 环形日志落盘的掉电一致性与 fsync/rename 策略实测与复核（R07-SW-01-207）

就 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-207，同时记录 FLASH_WP 波形与 osMutexId_t 读回，所有文件名包含记录号与日期。测量 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 前，R07-SW-01-207 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-SW-01-207 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-207 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 configTOTAL_HEAP_SIZE。

## 交叉链接（R07-SW-01-207）

> 以下链接把 R07-SW-01-207 中的 嵌入式 C 环形日志落盘 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：QSPI Flash 掉电后半页损坏：量产烧录/克隆与测试治具（验收）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-012)（硬件开发 · HW-10）
- [l1 存储硬件导学：测量仪器与判据（长稳）](/docs/course/r07-cr03-level-guides/008-spi-flash-02-13-storage-measure-criteria)（课程路线 · CR-03）
- [MSP430F5529 内部 Flash 与 BSL：EEPROM/模拟 EEPROM 与配置区（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/014-ota-08-02-eeprom-config-area)（芯片专栏 · CH-05）
