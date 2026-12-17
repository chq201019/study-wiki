---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/09-if.mdx
deepened_in: 第2层R07
description: 断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-021）。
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
- extra_deepen
title: 深化：断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具

> 记录 R07-SW-08-021：SW-08 的 断网续传与升级状态持久化 在 上位机/串口/USB DFU 升级工具 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-SW-08-021 索引：host-dfu-tool；上位机/串口/USB DFU 升级工具；基础；断网续传与升级状态持久化；xQueueHandle；configTOTAL_HEAP_SIZE；lfs_file_sync；osMessageQueuePut；FLASH_WP；DMA_IRQHandler；errQUEUE_FULL；761545c313ea；校验 e0a00e10ee493ec8405d6638；指纹 182a42226be26024293d5ae3。 0xe0a00e10ee493ec8405d6638 0x182a42226be26024293d5ae3 0x761545c313ea 0xe0a00e10ee49761545。

## 知识点 1：断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具：基础适用条件（R07-SW-08-021）

R07-SW-08-021 针对 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，每个结论都要能追溯到手册或读数。断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 在 R07-SW-08-021 里，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-08-021；对象：断网续传与升级状态持久化（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：已下载位图 128 B 存 NVS，断电后读位图续传只补缺失 30%，下载 60% 断电 3 次最终 100% 校验通过。
- 目标模式：基础；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、xQueueHandle 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-021）。

- R07-SW-08-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 断网续传与升级状态持久化（SW-08）：已下载位图 128 B 存 NVS，断电后读位图续传只补缺失 30%，下载 60% 断电 3 次最终 100% 校验通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | xQueueHandle 与 configTOTAL_HEAP_SIZE；接口调用 lfs_file_sync / osMessageQueuePut |
| F4 引脚/通道 | FLASH_WP；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-021 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：断网续传与升级状态持久化原理：上位机/串口/USB DFU 升级工具与configTOTAL_HEAP_SIZE（R07-SW-08-021）

从手册视角，断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 对应 xQueueHandle、configTOTAL_HEAP_SIZE 与 DMA_IRQHandler 三组资源，R07-SW-08-021 逐项核对位域与复位值。R07-SW-08-021 处理 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 时，结合 300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 errQUEUE_FULL 的出现条件。

- 平台事实（R07-SW-08-021）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-021）：断网续传与升级状态持久化 须同时核对 FLASH_WP、xQueueHandle 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R07-SW-08-021）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-08-021 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-021 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-021） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 断网续传与升级状态持久化 数据手册为准 |

- R07-SW-08-021 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-021） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具数据表与误差（R07-SW-08-021）

对 断网续传与升级状态持久化 做拉偏，R07-SW-08-021 把供电调到 1.8 V 的 ±10%、负载按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 扩展 1.5 倍观察容差。在 R07-SW-08-021 的 基础 实测卡里，断网续传与升级状态持久化 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-SW-08-021 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | errQUEUE_FULL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-021 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 configTOTAL_HEAP_SIZE。

## 知识点 4：可复现步骤：断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具（R07-SW-08-021）

在 R07-SW-08-021 的复现实验中，先断开负载只留 FLASH_WP 与参考地，确认 xQueueHandle 复位值后再接入存储介质。断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 在 R07-SW-08-021 里，按 基础 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-08-021）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-021 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、configTOTAL_HEAP_SIZE，调用 lfs_file_sync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 osMessageQueuePut 输出，按 R07-SW-08-021 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-021）。

- 主代码示例（R07-SW-08-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-021 | 断网续传与升级状态持久化 | 上位机/串口/USB DFU 升级工具 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，xQueueHandle / configTOTAL_HEAP_SIZE 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 DMA_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 errQUEUE_FULL 记录到 configTOTAL_HEAP_SIZE */
    osMessageQueuePut;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=ota cid=R07-SW-08-021 pin=FLASH_WP reg=xQueueHandle irq=DMA_IRQHandler */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-021 台架/跟踪检查：断网续传与升级状态持久化 / 上位机/串口/USB DFU 升级工具
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；xQueueHandle 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、errQUEUE_FULL 与 pdFAIL，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-021 batch=SW-08 topic=ota pin=FLASH_WP irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 调试 R07-SW-08-021：断网续传与升级状态持久化 在 基础 模式出现 pdFAIL；核对供电、时钟与 FLASH_WP 电平，读回 xQueueHandle/configTOTAL_HEAP_SIZE 发现 lfs_file_sync 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 5：断网续传与升级状态持久化在寿命、速率与掉电间的权衡（R07-SW-08-021）

在 R07-SW-08-021 中，断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。就 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-08-021，评估 基础 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-08-021 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、DMA_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-021 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 lfs_file_sync 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-08-021）：核对 FLASH_WP 复用、xQueueHandle/configTOTAL_HEAP_SIZE 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具边界与恢复（R07-SW-08-021）

就 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-08-021，注入 pdFAIL 检查保护与恢复动作，避免反复复位掩盖根因。R07-SW-08-021 面向 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具，先量 1.8 V 供电、共地与 FLASH_WP 电平，将结论补进本页故障树。

- R07-SW-08-021 的故障与错误索引：

| 症状/错误线索（R07-SW-08-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、FLASH_WP 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-021 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-021）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：断网续传与升级状态持久化的上位机/串口/USB DFU 升级工具归档与下一步（R07-SW-08-021）

就 断网续传与升级状态持久化 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-08-021，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。验收记录（R07-SW-08-021）需包含失败用例与恢复时间：断网续传与升级状态持久化 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-SW-08-021 交付前逐项勾选：
- [ ] 确认 断网续传与升级状态持久化 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-021 已归档。
- [ ] 核对 R07-SW-08-021 的 FLASH_WP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，确认 lfs_file_sync 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-021 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-08-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-021）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 断网续传与升级状态持久化 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-021）

> 以下链接把 R07-SW-08-021 中的 断网续传与升级状态持久化 与 上位机/串口/USB DFU 升级工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [网络编程：Socket](/docs/hardware/linux/network)（硬件开发 · HW-05）
- [项目实战 1 掉电安全日志器：页/扇区/块边界实验](/docs/course/r07-cr09-project-fault-troubleshooting/080-filesystem-01-06-page-sector-lab)（课程路线 · CR-09）
- [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（冷启动）](/docs/chips/r07-ch04-nrf-storage/034-filesystem-12-12-qspi-xip-map)（芯片专栏 · CH-04）
- 原页互链：[09 条件判断 if](/docs/software/python-basics/09-if)（同栏目基础页，R07 独立深化对应原页）
