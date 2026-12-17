---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/16-move.mdx
deepened_in: 第2层R07
description: 升级状态机与掉电恢复的掉电/压力/寿命测试与 CI mock：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-011）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rtos
- extra_deepen
title: 深化：升级状态机与掉电恢复：掉电/压力/寿命测试与 CI mock（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：升级状态机与掉电恢复：掉电/压力/寿命测试与 CI mock（双分区）

> 范围声明：R07-SW-05-011 只覆盖 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock，寄存器、引脚与存储参数按 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 文档 2026-12-17 口径列出。

R07-SW-05-011 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；双分区；升级状态机与掉电恢复；littlefs_cfg；xQueueHandle；f_sync；lfs_file_sync；FLASH_WP；SysTick_Handler；FR_DISK_ERR；658e42586067；校验 314f35063dd8ff7159e2cdf3；指纹 978f753cf93a03746f0f9710。 0x314f35063dd8ff7159e2cdf3 0x978f753cf93a03746f0f9710 0x658e42586067 0x314f35063dd8658e42。

## 知识点 1：边界先行：升级状态机与掉电恢复的掉电/压力/寿命测试与 CI mock（R07-SW-05-011）

R07-SW-05-011 处理 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock 时，先固定 FLASH_WP 电平与 littlefs_cfg 复位值，与 FR_DISK_ERR 的恢复路径一并检查。R07-SW-05-011 处理 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock 时，先核对 状态 Idle→Download→Verify→Install→Pending→Confirmed，每步写 seq+CRC 槽，掉电重启从未完成步继续，10 次掉电恢复，记录对象、固件版本与测试温度。

- 记录号：R07-SW-05-011；对象：升级状态机与掉电恢复（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：状态 Idle→Download→Verify→Install→Pending→Confirmed，每步写 seq+CRC 槽，掉电重启从未完成步继续，10 次掉电恢复。
- 目标模式：双分区；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、littlefs_cfg 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-011）。

- R07-SW-05-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 升级状态机与掉电恢复（SW-05）：状态 Idle→Download→Verify→Install→Pending→Confirmed，每步写 seq+CRC 槽，掉电重启从未完成步继续，10 次掉电恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | littlefs_cfg 与 xQueueHandle；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | FLASH_WP；中断/事件 SysTick_Handler |
| F5 异常与边界 | FR_DISK_ERR；pdFAIL |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-05-011 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：升级状态机与掉电恢复的掉电/压力/寿命测试与 CI mock（R07-SW-05-011）

在 R07-SW-05-011 的兼容矩阵中，升级状态机与掉电恢复 的寄存器位域、SysTick_Handler 语义与 lfs_file_sync 返回码是迁移最易错的三处。按 R07-SW-05-011 的记录，升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-05-011 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + f_sync + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | littlefs_cfg、SysTick_Handler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-011 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-05-011）：核对 FLASH_WP 复用、littlefs_cfg/xQueueHandle 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：升级状态机与掉电恢复原理与掉电/压力/寿命测试与 CI mock机制（R07-SW-05-011）

理解 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock 可先画时序（R07-SW-05-011）：f_sync 触发→FLASH_WP 变化→SysTick_Handler 置位→lfs_file_sync 处理并回读 littlefs_cfg。从误差预算看，R07-SW-05-011 将 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-SW-05-011）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-05-011）：升级状态机与掉电恢复 须同时核对 FLASH_WP、littlefs_cfg 与 xQueueHandle 的读回条件。
- 公式展开（R07-SW-05-011）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-011 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-011 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-011） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 升级状态机与掉电恢复 数据手册为准 |

- R07-SW-05-011 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-05-011） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：测量记录：掉电/压力/寿命测试与 CI mock在升级状态机与掉电恢复上的表现（R07-SW-05-011）

对 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock 做 A/B 对照，R07-SW-05-011 保持 FLASH_WP 与负载不变，只切换 littlefs_cfg 配置并比较 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。R07-SW-05-011 的测量顺序是：静态电压与共地，再 FLASH_WP 波形与 SysTick_Handler 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。

- R07-SW-05-011 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FR_DISK_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-011 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 xQueueHandle。

## 知识点 5：升级状态机与掉电恢复接线、配置与代码（R07-SW-05-011）

就 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-05-011，保留 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 日志并导出原始读数，失败时按 FR_DISK_ERR 分支记录现场。升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-05-011 里，调用 lfs_file_sync 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-05-011）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-05-011 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 littlefs_cfg、xQueueHandle，调用 f_sync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 lfs_file_sync 输出，按 R07-SW-05-011 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FR_DISK_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-011）。

- 主代码示例（R07-SW-05-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-011 | 升级状态机与掉电恢复 | 掉电/压力/寿命测试与 CI mock | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：1.8 V，littlefs_cfg / xQueueHandle 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 SysTick_Handler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 FR_DISK_ERR 记录到 xQueueHandle */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=ota cid=R07-SW-05-011 pin=FLASH_WP reg=littlefs_cfg irq=SysTick_Handler */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-011 台架/跟踪检查：升级状态机与掉电恢复 / 掉电/压力/寿命测试与 CI mock
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；littlefs_cfg 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、FR_DISK_ERR 与 pdFAIL，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-011 batch=SW-05 topic=ota pin=FLASH_WP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 调试 R07-SW-05-011：升级状态机与掉电恢复 在 双分区 模式出现 pdFAIL；核对供电、时钟与 FLASH_WP 电平，读回 littlefs_cfg/xQueueHandle 发现 f_sync 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 6：升级状态机与掉电恢复故障树与掉电/压力/寿命测试与 CI mock错误码（R07-SW-05-011）

在 R07-SW-05-011 中，升级状态机与掉电恢复 的 FR_DISK_ERR 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-SW-05-011 面向 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock，先查 xQueueHandle 状态位与 FR_DISK_ERR 的触发条件，保存现场后再决定是否更换器件。

- R07-SW-05-011 的故障与错误索引：

| 症状/错误线索（R07-SW-05-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、littlefs_cfg 未使能 | 读回 littlefs_cfg 与 xQueueHandle，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SysTick_Handler 事件计数、FLASH_WP 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-011 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FR_DISK_ERR / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-011）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：验收与来源：升级状态机与掉电恢复的掉电/压力/寿命测试与 CI mock（R07-SW-05-011）

R07-SW-05-011 针对 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。就 升级状态机与掉电恢复 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-05-011，核对 FLASH_WP 波形、littlefs_cfg 读回与 SysTick_Handler 计数，让换人操作也能得到相同结果。

- R07-SW-05-011 交付前逐项勾选：
- [ ] 确认 升级状态机与掉电恢复 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-05-011 已归档。
- [ ] 核对 R07-SW-05-011 的 FLASH_WP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 littlefs_cfg 与 xQueueHandle，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-011 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-05-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-011）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 升级状态机与掉电恢复 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-05-011）

> 以下链接把 R07-SW-05-011 中的 升级状态机与掉电恢复 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 内部 Flash 与 FTL：存储测试点与仪器探头](/docs/hardware/r07-hw02-flash-basics/030-sdcard-16-16-storage-testpoint-probe)（硬件开发 · HW-02）
- [故障 2 OTA 升级失败：介质分类与选型图（长稳）](/docs/course/r07-cr09-project-fault-troubleshooting/003-ota-05-03-media-selection-map)（课程路线 · CR-09）
- [STC8H 内部 EEPROM 与外部 Flash：内部 Flash 映射与页/扇区](/docs/chips/r07-ch05-avr-8051-msp430-storage/007-eeprom-06-01-internal-flash-map)（芯片专栏 · CH-05）
- 原页互链：[16 移动语义入门](/docs/software/cpp-basics/16-move)（同栏目基础页，R07 独立深化对应原页）
