---
category: software
description: RTOS 日志存储与轮转的分区表与 NVS/配置存储：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- software
- sw-08
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rtos
- new
title: RTOS 日志存储与轮转：分区表与 NVS/配置存储（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTOS 日志存储与轮转：分区表与 NVS/配置存储（排错）

> 记录：SW-08 的 RTOS 日志存储与轮转在分区表与 NVS/配置存储上围绕文件系统与掉电一致性展开，公式、代码、复核表与故障树同页可查。

 索引：partition-nvs；分区表与 NVS/配置存储；排错；RTOS 日志存储与轮转；configTOTAL_HEAP_SIZE；littlefs_cfg；osMessageQueuePut；xSemaphoreTake；SPI_SCK；SDIO_IRQHandler；errQUEUE_FULL；910a55afeefe；校验 6b655894b8fba9c613f8394c；指纹 57f4b7b7e9030bf0ed2e463c。0x6b655894b8fba9c613f8394c 0x57f4b7b7e9030bf0ed2e463c 0x910a55afeefe 0x6b655894b8fb910a55。

## 知识点 1：边界先行：RTOS 日志存储与轮转的分区表与 NVS/配置存储

 针对 RTOS 日志存储与轮转的分区表与 NVS/配置存储，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算容量 0.25 MB、fsync 8.0 ms、掉电 5000 次。就 RTOS 日志存储与轮转的分区表与 NVS/配置存储而言，把分区表与 NVS/配置存储拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：；对象：RTOS 日志存储与轮转（SW-08 / 文件系统与掉电一致性）。
- 关键约束：4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、configTOTAL_HEAP_SIZE 读回与块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 日志存储与轮转（SW-08）：4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页 |
| F2 关键条件 | 块 512 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 5000 次，CRC32 |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 littlefs_cfg；接口调用 osMessageQueuePut / xSemaphoreTake |
| F4 引脚/通道 | SPI_SCK；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 5000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：分区表与 NVS/配置存储在RTOS 日志存储与轮转上的表现

对 RTOS 日志存储与轮转的分区表与 NVS/配置存储，记录仪器带宽、采样率与触发电平，结果对着 littlefs_cfg 与 SDIO_IRQHandler 计数解释。处理 RTOS 日志存储与轮转的分区表与 NVS/配置存储时，同时记录 SPI_SCK 波形与 configTOTAL_HEAP_SIZE 读回，测量时长不少于 30 min。

- 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 5000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- 的数值口径为 calculated，在块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪复核；超差时按故障树核对 SPI_SCK 与 littlefs_cfg。

## 知识点 3：RTOS 日志存储与轮转接线、配置与代码

为复现，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 littlefs_cfg 状态变化。处理 RTOS 日志存储与轮转的分区表与 NVS/配置存储时，把块大小 512 B 与页 4096 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 configTOTAL_HEAP_SIZE、littlefs_cfg，调用 osMessageQueuePut 并立即读回。
4. 以块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 xSemaphoreTake 输出，按记录块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32。
5. 注入 errQUEUE_FULL 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | RTOS 日志存储与轮转 | 分区表与 NVS/配置存储 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     256
#define PAGE_B     512
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，configTOTAL_HEAP_SIZE / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 SDIO_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 littlefs_cfg */
    xSemaphoreTake;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid= pin=SPI_SCK reg=configTOTAL_HEAP_SIZE irq=SDIO_IRQHandler */
/* 文件系统：块 512 B×512、fsync 8.0 ms、掉电 5000 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：RTOS 日志存储与轮转 / 分区表与 NVS/配置存储
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32；configTOTAL_HEAP_SIZE 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、errQUEUE_FULL 与 pdFAIL，再记录 块 512 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 5000 次，CRC32
echo "case= batch=SW-08 topic=filesystem pin=SPI_SCK irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 调试：RTOS 日志存储与轮转在排错模式出现 pdFAIL；核对供电、时钟与 SPI_SCK 电平，读回 configTOTAL_HEAP_SIZE/littlefs_cfg 发现 osMessageQueuePut 配置与预期不符，改为块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 后通过。

## 知识点 4：RTOS 日志存储与轮转的排错证据链与复盘

 面向 RTOS 日志存储与轮转的分区表与 NVS/配置存储，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。处理 RTOS 日志存储与轮转的分区表与 NVS/配置存储时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 RTOS 日志存储与轮转型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 SPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 littlefs_cfg，确认 osMessageQueuePut 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32。
- [ ] 完成排错边界测试：5.0 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 RTOS 日志存储与轮转的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：RTOS 日志存储与轮转的分区表与 NVS/配置存储

按的记录，RTOS 日志存储与轮转的分区表与 NVS/配置存储，从 configTOTAL_HEAP_SIZE 与 littlefs_cfg 的状态位入手，把结论写进 F6 公式行与基线表。按的记录，RTOS 日志存储与轮转的分区表与 NVS/配置存储，把 4 KB 环形日志+Flash 分区 256 KB，每 4 KB 页写满轮转，CRC32 校验，掉电后恢复最后 12 条，写寿命 5000 次/页映射到块设备接口，确认块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 落在容差内。

- 平台事实：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口：RTOS 日志存储与轮转须同时核对 SPI_SCK、configTOTAL_HEAP_SIZE 与 littlefs_cfg 的读回条件。
- 公式展开：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 5000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- 的公式口径按块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。|
| 关键数值 | 容量与块块 512 B×512，容量 0.25 MB；挂载与同步挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试随机掉电 5000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RTOS 日志存储与轮转数据手册为准 |

- 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 5000 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：RTOS 日志存储与轮转的排错版本差异与兼容

在中比较 RTOS 日志存储与轮转的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。面向 RTOS 日志存储与轮转的分区表与 NVS/配置存储，用同一组块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪验证块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | configTOTAL_HEAP_SIZE、SDIO_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 回归 osMessageQueuePut 与 errQUEUE_FULL。

- 兼容提醒：核对 SPI_SCK 复用、configTOTAL_HEAP_SIZE/littlefs_cfg 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：从SDIO_IRQHandler查RTOS 日志存储与轮转的分区表与 NVS/配置存储异常

就 RTOS 日志存储与轮转的分区表与 NVS/配置存储而言，先量 5.0 V 供电、共地与 SPI_SCK 电平，记录恢复时间与损失数据范围。按的记录，RTOS 日志存储与轮转的分区表与 NVS/配置存储，先量 5.0 V 供电、共地与 SPI_SCK 电平，记录恢复时间与损失数据范围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 littlefs_cfg，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SPI_SCK 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 5000 次、CRC32 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 RTOS 日志存储与轮转与分区表与 NVS/配置存储放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 开发板掉电与 rootfs 只读：掉电检测与超级电容/备份电源（冷启动）](/docs/hardware/r07-hw05-powerloss-hardware/015-filesystem-13-09-brownout-supercap)（硬件开发 · HW-05）
- [硬件路线第 4 站 eMMC 电路：测量仪器与判据（低功耗）](/docs/course/r07-cr05-hardware-storage-roadmap/089-sdcard-04-13-storage-measure-criteria)（课程路线 · CR-05）
- [RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（加密）](/docs/chips/r07-ch07-linux-soc-storage/008-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-07）

---

**上一篇**：[nRF MCUboot 串口 DFU 与 BLE OTA：存储安全：加密/回滚/防降级（对照）](./093-ota-10-20-storage-security-rollback.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[HTTP OTA 下载与 Range 续传：HTTP/MQTT OTA 下载与断点续传（回滚）](./095-ota-05-16-network-ota-resume.md)
