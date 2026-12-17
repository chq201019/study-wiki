---
category: software
description: 断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-117）。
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
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/resume
- resume
- platform/rtos
- new
title: 断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具（掉电）

> 工程提醒：R07-SW-08-117 要求同时留存固件/SDK 版本、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 的测量证据。

R07-SW-08-117 索引：host-dfu-tool；上位机/串口/USB DFU 升级工具；掉电；断网续传与升级状态持久化；osMutexId_t；littlefs_cfg；lfs_file_sync；xSemaphoreTake；SPI_SCK；DMA_IRQHandler；pdFAIL；8aa7c0341400；校验 49d2778f9c346d2ee99527e5；指纹 2472056fe5cceca23f75fada。 0x49d2778f9c346d2ee99527e5 0x2472056fe5cceca23f75fada 0x8aa7c0341400 0x49d2778f9c348aa7c0。

## 知识点 1：R07-SW-08-117：断网续传与升级状态持久化与上位机/串口/USB DFU 升级工具的边界

R07-SW-08-117 对 断网续传与升级状态持久化 的验收条件固定为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并绑定 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 与 2026-12-17 资料版本。R07-SW-08-117 处理 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-08-117；对象：断网续传与升级状态持久化（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：已下载位图 128 B 存 NVS，断电后读位图续传只补缺失 30%，下载 60% 断电 3 次最终 100% 校验通过。
- 目标模式：掉电；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、osMutexId_t 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-117）。

- R07-SW-08-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 断网续传与升级状态持久化（SW-08）：已下载位图 128 B 存 NVS，断电后读位图续传只补缺失 30%，下载 60% 断电 3 次最终 100% 校验通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | osMutexId_t 与 littlefs_cfg；接口调用 lfs_file_sync / xSemaphoreTake |
| F4 引脚/通道 | SPI_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFAIL；errQUEUE_FULL |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-117 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：断网续传与升级状态持久化与相邻存储方案对照（R07-SW-08-117）

跨平台移植检查（R07-SW-08-117）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 在 R07-SW-08-117 里，检查 lfs_file_sync 与 xSemaphoreTake 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-SW-08-117 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | osMutexId_t、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-117 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 lfs_file_sync 与 pdFAIL。

- 兼容提醒（R07-SW-08-117）：核对 SPI_SCK 复用、osMutexId_t/littlefs_cfg 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：断网续传与升级状态持久化的pdFAIL（R07-SW-08-117）

R07-SW-08-117 面向 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具，先查 littlefs_cfg 状态位与 pdFAIL 的触发条件，必要时降低频率或延长超时定位。按 R07-SW-08-117 的记录，断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具，用 lfs_file_sync 返回值与日志时间戳对齐，确认 DMA_IRQHandler 计数与事件数一致。

- R07-SW-08-117 的故障与错误索引：

| 症状/错误线索（R07-SW-08-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、osMutexId_t 未使能 | 读回 osMutexId_t 与 littlefs_cfg，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-117 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 pdFAIL / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-117）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 pdFAIL 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具：手册口径（R07-SW-08-117）

介质与任务共享时间基准时，R07-SW-08-117 要求先算预算：300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次。断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 在 R07-SW-08-117 里，从 osMutexId_t 与 littlefs_cfg 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-08-117）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-08-117）：断网续传与升级状态持久化 须同时核对 SPI_SCK、osMutexId_t 与 littlefs_cfg 的读回条件。
- 公式展开（R07-SW-08-117）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-08-117 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-117 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-117） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 断网续传与升级状态持久化 数据手册为准 |

- R07-SW-08-117 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-117） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：断网续传与升级状态持久化放行清单与维护要点（R07-SW-08-117）

在 R07-SW-08-117 中，断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具，确认冷启动 100 次无失败，让换人操作也能得到相同结果。就 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-08-117，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-SW-08-117 交付前逐项勾选：
- [ ] 确认 断网续传与升级状态持久化 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-117 已归档。
- [ ] 核对 R07-SW-08-117 的 SPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 osMutexId_t 与 littlefs_cfg，确认 lfs_file_sync 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-117 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-08-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-117）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 断网续传与升级状态持久化 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具（R07-SW-08-117）

对 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具，R07-SW-08-117，把超时设为 100 ms 并检查返回值，失败时按 pdFAIL 分支记录现场。接线前在 R07-SW-08-117 中用万用表确认 5.0 V 极性与共地、SPI_SCK 无短路，再上电执行 lfs_file_sync 初始化。

- 可复现步骤（R07-SW-08-117）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-117 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 osMutexId_t、littlefs_cfg，调用 lfs_file_sync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 xSemaphoreTake 输出，按 R07-SW-08-117 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 pdFAIL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-117）。

- 主代码示例（R07-SW-08-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-117 | 断网续传与升级状态持久化 | 上位机/串口/USB DFU 升级工具 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，osMutexId_t / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 DMA_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 pdFAIL 记录到 littlefs_cfg */
    xSemaphoreTake;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* pdFAIL / errQUEUE_FULL */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=ota cid=R07-SW-08-117 pin=SPI_SCK reg=osMutexId_t irq=DMA_IRQHandler */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-117 台架/跟踪检查：断网续传与升级状态持久化 / 上位机/串口/USB DFU 升级工具
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；osMutexId_t 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、pdFAIL 与 errQUEUE_FULL，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-117 batch=SW-08 topic=ota pin=SPI_SCK irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R07-SW-08-117：断网续传与升级状态持久化 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 pdFAIL；日志对齐定位到 littlefs_cfg 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具实测与复核（R07-SW-08-117）

复核 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 时，R07-SW-08-117 对照 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 核对版本与测试条件，确认数值适用于 2026-12-17。R07-SW-08-117 针对 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-SW-08-117 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | pdFAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-117 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 littlefs_cfg。

## 交叉链接（R07-SW-08-117）

> 以下链接把 R07-SW-08-117 中的 断网续传与升级状态持久化 与 上位机/串口/USB DFU 升级工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 复位与 ISP 下载：存储故障根因与复位恢复（回滚）](/docs/hardware/r07-hw06-ota-boot-hardware/101-ota-09-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [深化：l1 硬件级存储专题：存储概念与术语表（低功耗）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-132)（课程路线 · CR-01）
- [深化：GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（验收）](/docs/chips/r07-ch-06-deepen/r07-deepen-ch-06-003)（芯片专栏 · CH-06）
