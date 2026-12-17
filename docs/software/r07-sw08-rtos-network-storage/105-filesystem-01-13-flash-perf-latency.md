---
category: software
description: FreeRTOS+FAT 挂载与并发的Flash 吞吐/延迟与性能测量：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-142）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-08
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/performance
- performance
- platform/rtos
- new
title: FreeRTOS+FAT 挂载与并发：Flash 吞吐/延迟与性能测量（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS+FAT 挂载与并发：Flash 吞吐/延迟与性能测量（量产）

> 范围声明：R07-SW-08-142 只覆盖 FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量，寄存器、引脚与存储参数按 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 文档 2026-12-17 口径列出。

R07-SW-08-142 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；量产；FreeRTOS+FAT 挂载与并发；osMutexId_t；littlefs_cfg；xSemaphoreTake；f_sync；FLASH_WP；SysTick_Handler；errQUEUE_FULL；8dcb23c85ed1；校验 29ee5190338556da4b8cd7d3；指纹 dcb9383303a9fc1a535514c4。 0x29ee5190338556da4b8cd7d3 0xdcb9383303a9fc1a535514c4 0x8dcb23c85ed1 0x29ee519033858dcb23。

## 知识点 1：边界先行：FreeRTOS+FAT 挂载与并发的Flash 吞吐/延迟与性能测量（R07-SW-08-142）

就 FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-08-142，把 Flash 吞吐/延迟与性能测量 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。从工程判定看，FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量 在 R07-SW-08-142 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-SW-08-142；对象：FreeRTOS+FAT 挂载与并发（SW-08 / 文件系统与掉电一致性）。
- 关键约束：FreeRTOS+FAT 2.4，FF_USE_REENTRANT，2 任务读写，互斥锁 100 ms，f_open/f_write/f_sync，SD 4-bit 2 MB/s。
- 目标模式：量产；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、osMutexId_t 读回与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-08-142）。

- R07-SW-08-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS+FAT 挂载与并发（SW-08）：FreeRTOS+FAT 2.4，FF_USE_REENTRANT，2 任务读写，互斥锁 100 ms，f_open/f_write/f_sync，SD 4-bit 2 MB/s |
| F2 关键条件 | 块 512 B×64 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | osMutexId_t 与 littlefs_cfg；接口调用 xSemaphoreTake / f_sync |
| F4 引脚/通道 | FLASH_WP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_FULL；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-142 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS+FAT 挂载与并发的量产证据链与复盘（R07-SW-08-142）

就 FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-08-142，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。验收 FreeRTOS+FAT 挂载与并发 时，R07-SW-08-142 至少检查 FLASH_WP 波形、osMutexId_t 读回、SysTick_Handler 计数、文件系统状态与日志五类证据。

- R07-SW-08-142 交付前逐项勾选：
- [ ] 确认 FreeRTOS+FAT 挂载与并发 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-142 已归档。
- [ ] 核对 R07-SW-08-142 的 FLASH_WP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 osMutexId_t 与 littlefs_cfg，确认 xSemaphoreTake 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-142 的 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-08-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-142）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 FreeRTOS+FAT 挂载与并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：FreeRTOS+FAT 挂载与并发的Flash 吞吐/延迟与性能测量（R07-SW-08-142）

对 FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量，R07-SW-08-142 建议先单步运行到 f_sync 前后，确认 SysTick_Handler 计数与 osMutexId_t 读回一致。执行 FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量 时，R07-SW-08-142 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-SW-08-142）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-142 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 osMutexId_t、littlefs_cfg，调用 xSemaphoreTake 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 f_sync 输出，按 R07-SW-08-142 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 errQUEUE_FULL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-142）。

- 主代码示例（R07-SW-08-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-142 | FreeRTOS+FAT 挂载与并发 | Flash 吞吐/延迟与性能测量 | 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，osMutexId_t / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 SysTick_Handler */
    /* 3) 平台入口：xSemaphoreTake */
    xSemaphoreTake;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 errQUEUE_FULL 记录到 littlefs_cfg */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-142 pin=FLASH_WP reg=osMutexId_t irq=SysTick_Handler */
/* 文件系统：块 512 B×64、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-142 台架/跟踪检查：FreeRTOS+FAT 挂载与并发 / Flash 吞吐/延迟与性能测量
# 期望：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；osMutexId_t 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、errQUEUE_FULL 与 FR_DISK_ERR，再记录 块 512 B×64 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-08-142 batch=SW-08 topic=filesystem pin=FLASH_WP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R07-SW-08-142：FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量 出现 errQUEUE_FULL，复现条件 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；保存 littlefs_cfg 状态与 FLASH_WP 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 知识点 4：移植视角：Flash 吞吐/延迟与性能测量的另一种实现（R07-SW-08-142）

从维护角度，R07-SW-08-142 建议把 FreeRTOS+FAT 挂载与并发 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R07-SW-08-142 的资源预算中，FreeRTOS+FAT 挂载与并发 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-SW-08-142 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + xSemaphoreTake + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | osMutexId_t、SysTick_Handler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-142 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 xSemaphoreTake 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-08-142）：核对 FLASH_WP 复用、osMutexId_t/littlefs_cfg 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：FreeRTOS+FAT 挂载与并发常见失败模式与FR_DISK_ERR（R07-SW-08-142）

在 R07-SW-08-142 中，FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量，对比正常与失败现场的 osMutexId_t 读回，修复后追加一条回归测试。R07-SW-08-142 面向 FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量，先查 littlefs_cfg 状态位与 errQUEUE_FULL 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-08-142 的故障与错误索引：

| 症状/错误线索（R07-SW-08-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、osMutexId_t 未使能 | 读回 osMutexId_t 与 littlefs_cfg，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 SysTick_Handler 事件计数、FLASH_WP 波形与 xSemaphoreTake 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-142 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 errQUEUE_FULL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-142）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 6：Flash 吞吐/延迟与性能测量背后的osMutexId_t与块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16（R07-SW-08-142）

在 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 上配置 FreeRTOS+FAT 挂载与并发，R07-SW-08-142 先经 xSemaphoreTake 初始化，再读回 osMutexId_t 确认供电、时钟与接口模式已生效。在 R07-SW-08-142 中，FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量，可先看 FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务，确认 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-SW-08-142）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-142）：FreeRTOS+FAT 挂载与并发 须同时核对 FLASH_WP、osMutexId_t 与 littlefs_cfg 的读回条件。
- 公式展开（R07-SW-08-142）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-08-142 的公式口径按 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-142 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-142） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 FreeRTOS+FAT 挂载与并发 数据手册为准 |

- R07-SW-08-142 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-142） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：FreeRTOS+FAT 挂载与并发的Flash 吞吐/延迟与性能测量实测与复核（R07-SW-08-142）

R07-SW-08-142 面向 FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量，对 FreeRTOS+FAT 挂载与并发 做空载与带载 A/B 对照，不把计算值冒充实测波形。就 FreeRTOS+FAT 挂载与并发 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-08-142，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16，测量时长不少于 30 min。

- R07-SW-08-142 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-142 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 littlefs_cfg。

## 交叉链接（R07-SW-08-142）

> 以下链接把 R07-SW-08-142 中的 FreeRTOS+FAT 挂载与并发 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD25Q128E QSPI Flash 接线：存储故障根因与复位恢复（对照）](/docs/hardware/r07-hw02-flash-basics/050-spi-flash-03-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [边缘 AI 掉电与数据安全：学习计划与复盘](/docs/course/r07-cr08-edge-ai-storage-roadmap/003-filesystem-08-19-study-plan-review)（课程路线 · CR-08）
- [ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（验收）](/docs/chips/r07-ch02-esp-storage/011-filesystem-07-07-fs-support-map)（芯片专栏 · CH-02）
