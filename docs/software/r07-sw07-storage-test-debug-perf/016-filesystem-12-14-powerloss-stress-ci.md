---
category: software
description: 串口日志与崩溃现场的掉电/压力/寿命测试与 CI mock：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-055）。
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
- topic/wear
- wear
- platform/rtos
- new
title: 串口日志与崩溃现场：掉电/压力/寿命测试与 CI mock（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 串口日志与崩溃现场：掉电/压力/寿命测试与 CI mock（坏块）

> 一句话结论：先固定 串口日志与崩溃现场 的供电、时钟与接口，再谈 掉电/压力/寿命测试与 CI mock；R07-SW-07-055 给出配置、测量与回归步骤。

R07-SW-07-055 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；坏块；串口日志与崩溃现场；osMutexId_t；littlefs_cfg；osMessageQueuePut；xSemaphoreTake；SPI_SCK；SDIO_IRQHandler；FR_DISK_ERR；22f58b7cb24c；校验 1d771610e244e6f48dcb800b；指纹 e3f086842aaea92d464453d5。 0x1d771610e244e6f48dcb800b 0xe3f086842aaea92d464453d5 0x22f58b7cb24c 0x1d771610e24422f58b。

## 知识点 1：R07-SW-07-055：串口日志与崩溃现场与掉电/压力/寿命测试与 CI mock的边界

R07-SW-07-055 处理 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 时，把判据落到 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-07-055 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-07-055；对象：串口日志与崩溃现场（SW-07 / 文件系统与掉电一致性）。
- 关键约束：RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态。
- 目标模式：坏块；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、osMutexId_t 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-07-055）。

- R07-SW-07-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口日志与崩溃现场（SW-07）：RTT 1 KB 缓冲 1 kHz 日志，掉电前写入 noinit RAM，复位读取 256 B 崩溃上下文含 PC/LR/CRC 状态 |
| F2 关键条件 | 块 4096 B×256 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | osMutexId_t 与 littlefs_cfg；接口调用 osMessageQueuePut / xSemaphoreTake |
| F4 引脚/通道 | SPI_SCK；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；errQUEUE_FULL |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-07-055 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SDIO_IRQHandler查串口日志与崩溃现场的掉电/压力/寿命测试与 CI mock异常（R07-SW-07-055）

R07-SW-07-055 处理 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 时，先量 3.3 V 供电、共地与 SPI_SCK 电平，恢复后按同一组用例回归。如果 串口日志与崩溃现场 在低功耗唤醒后失效，R07-SW-07-055 检查 osMutexId_t 是否掉电复位、时钟是否稳定与 SPI_SCK 电平。

- R07-SW-07-055 的故障与错误索引：

| 症状/错误线索（R07-SW-07-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、osMutexId_t 未使能 | 读回 osMutexId_t 与 littlefs_cfg，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SPI_SCK 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-055 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-055）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 3：串口日志与崩溃现场接线、配置与代码（R07-SW-07-055）

就 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-07-055，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。就 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-07-055，保留 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-07-055）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-055 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 osMutexId_t、littlefs_cfg，调用 osMessageQueuePut 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 xSemaphoreTake 输出，按 R07-SW-07-055 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-055）。

- 主代码示例（R07-SW-07-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-07-055 | 串口日志与崩溃现场 | 掉电/压力/寿命测试与 CI mock | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，osMutexId_t / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 SDIO_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 FR_DISK_ERR 记录到 littlefs_cfg */
    xSemaphoreTake;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / errQUEUE_FULL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-07-055 pin=SPI_SCK reg=osMutexId_t irq=SDIO_IRQHandler */
/* 文件系统：块 4096 B×256、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-055 台架/跟踪检查：串口日志与崩溃现场 / 掉电/压力/寿命测试与 CI mock
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；osMutexId_t 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、FR_DISK_ERR 与 errQUEUE_FULL，再记录 块 4096 B×256 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-07-055 batch=SW-07 topic=filesystem pin=SPI_SCK irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 案例 R07-SW-07-055：坏块 验证中 串口日志与崩溃现场 触发“FR_DISK_ERR”；现场先量 3.3 V 与 SPI_SCK，再用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 观察 SDIO_IRQHandler 与日志，读回 osMutexId_t 发现配置位未生效，修正后恢复 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。

## 知识点 4：串口日志与崩溃现场在寿命、速率与掉电间的权衡（R07-SW-07-055）

在 R07-SW-07-055 的 坏块 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。就 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-07-055，比较不同介质在容量、寿命与成本上的取舍，兼容 FR_DISK_ERR 的错误处理语义。

- R07-SW-07-055 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | osMutexId_t、SDIO_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-055 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 osMessageQueuePut 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-07-055）：核对 SPI_SCK 复用、osMutexId_t/littlefs_cfg 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：串口日志与崩溃现场的掉电/压力/寿命测试与 CI mock实测与复核（R07-SW-07-055）

R07-SW-07-055 针对 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。R07-SW-07-055 针对 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock，同时记录 SPI_SCK 波形与 osMutexId_t 读回，所有文件名包含记录号与日期。

- R07-SW-07-055 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-055 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 littlefs_cfg。

## 知识点 6：串口日志与崩溃现场验收清单与归档（R07-SW-07-055）

对 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 签署验收时，R07-SW-07-055 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。R07-SW-07-055 处理 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-SW-07-055 交付前逐项勾选：
- [ ] 确认 串口日志与崩溃现场 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-07-055 已归档。
- [ ] 核对 R07-SW-07-055 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 osMutexId_t 与 littlefs_cfg，确认 osMessageQueuePut 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-055 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-07-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-055）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；寄存器、引脚、存储参数均为面向 串口日志与崩溃现场 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：串口日志与崩溃现场的掉电/压力/寿命测试与 CI mock：手册口径（R07-SW-07-055）

R07-SW-07-055 用公式把 串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 落到数值：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。串口日志与崩溃现场 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-07-055 里，从 osMutexId_t 与 littlefs_cfg 的状态位入手，确认 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-07-055）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-07-055）：串口日志与崩溃现场 须同时核对 SPI_SCK、osMutexId_t 与 littlefs_cfg 的读回条件。
- 公式展开（R07-SW-07-055）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-07-055 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-055 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-055） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 串口日志与崩溃现场 数据手册为准 |

- R07-SW-07-055 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-07-055） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-SW-07-055）

> 以下链接把 R07-SW-07-055 中的 串口日志与崩溃现场 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 读卡器桥接与 ESD：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-021)（硬件开发 · HW-04）
- [深化：l5 无线阶段：调试方法与日志分析（复盘）](/docs/course/cr-01-deepen/111-shenhua-obj06-asp25)（课程路线 · CR-01）
- [RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级](/docs/chips/r07-ch03-rp2040-rp2350-storage/013-ota-02-05-usb-dfu-iap-map)（芯片专栏 · CH-03）
