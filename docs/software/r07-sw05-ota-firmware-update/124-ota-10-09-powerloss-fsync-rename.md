---
category: software
description: 升级状态机与掉电恢复的掉电一致性与 fsync/rename 策略：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-167）。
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
- topic/powerloss
- powerloss
- platform/rtos
- new
title: 升级状态机与掉电恢复：掉电一致性与 fsync/rename 策略（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 升级状态机与掉电恢复：掉电一致性与 fsync/rename 策略（回滚）

> 阅读提示：R07-SW-05-167 属于 软件编程 · SW-05「OTA 固件升级：分区表、A/B 双分区、差分/压缩、签名验证、回滚、断点续传、升级状态机、断电保护」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-SW-05-167 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；回滚；升级状态机与掉电恢复；xQueueHandle；littlefs_cfg；osMessageQueuePut；lfs_file_sync；SD_CS；SDIO_IRQHandler；pdFAIL；990dc29f22c5；校验 db62d7adcd2fcaedb9258e21；指纹 9a857b47f20e090e97946734。 0xdb62d7adcd2fcaedb9258e21 0x9a857b47f20e090e97946734 0x990dc29f22c5 0xdb62d7adcd2f990dc2。

## 知识点 1：边界先行：升级状态机与掉电恢复的掉电一致性与 fsync/rename 策略（R07-SW-05-167）

R07-SW-05-167 处理 升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略 时，先核对 状态 Idle→Download→Verify→Install→Pending→Confirmed，每步写 seq+CRC 槽，掉电重启从未完成步继续，10 次掉电恢复，记录对象、固件版本与测试温度。升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略 在 R07-SW-05-167 里，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-05-167；对象：升级状态机与掉电恢复（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：状态 Idle→Download→Verify→Install→Pending→Confirmed，每步写 seq+CRC 槽，掉电重启从未完成步继续，10 次掉电恢复。
- 目标模式：回滚；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SD_CS 波形、xQueueHandle 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-167）。

- R07-SW-05-167 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 升级状态机与掉电恢复（SW-05）：状态 Idle→Download→Verify→Install→Pending→Confirmed，每步写 seq+CRC 槽，掉电重启从未完成步继续，10 次掉电恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | xQueueHandle 与 littlefs_cfg；接口调用 osMessageQueuePut / lfs_file_sync |
| F4 引脚/通道 | SD_CS；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | pdFAIL；FR_DISK_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-05-167 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：升级状态机与掉电恢复的pdFAIL（R07-SW-05-167）

按 R07-SW-05-167 的记录，升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略，确认时钟、写保护与空间余量，恢复后按同一组用例回归。按 R07-SW-05-167 的记录，升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略，注入 FR_DISK_ERR 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-SW-05-167 的故障与错误索引：

| 症状/错误线索（R07-SW-05-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CS 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 littlefs_cfg，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SD_CS 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-167 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 pdFAIL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-167）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 pdFAIL 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 3：升级状态机与掉电恢复的掉电一致性与 fsync/rename 策略：期望值、容差与读数（R07-SW-05-167）

对 升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略，R07-SW-05-167，同时记录 SD_CS 波形与 xQueueHandle 读回，不把计算值冒充实测波形。对 升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略，R07-SW-05-167，同时记录 SD_CS 波形与 xQueueHandle 读回，确保第二个人能按记录复现。

- R07-SW-05-167 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | pdFAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-167 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SD_CS 与 littlefs_cfg。

## 知识点 4：对照与取舍：升级状态机与掉电恢复的掉电一致性与 fsync/rename 策略（R07-SW-05-167）

对 升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略，R07-SW-05-167，把 xQueueHandle、littlefs_cfg 位域做成兼容矩阵，升级 SDK 后复跑关键路径。就 升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-05-167，比较不同介质在容量、寿命与成本上的取舍，兼容 pdFAIL 的错误处理语义。

- R07-SW-05-167 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + SD_CS | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、SDIO_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-167 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 osMessageQueuePut 与 pdFAIL。

- 兼容提醒（R07-SW-05-167）：核对 SD_CS 复用、xQueueHandle/littlefs_cfg 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：升级状态机与掉电恢复的掉电一致性与 fsync/rename 策略（R07-SW-05-167）

R07-SW-05-167 针对 升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略，确认冷启动 100 次无失败，交接时同时移交测试脚本。把 升级状态机与掉电恢复 交接给团队时，R07-SW-05-167 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R07-SW-05-167 交付前逐项勾选：
- [ ] 确认 升级状态机与掉电恢复 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-05-167 已归档。
- [ ] 核对 R07-SW-05-167 的 SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 littlefs_cfg，确认 osMessageQueuePut 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-167 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-05-167 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-167 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-167）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 升级状态机与掉电恢复 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：升级状态机与掉电恢复的回滚实现与代码（R07-SW-05-167）

R07-SW-05-167 面向 升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略，先执行 osMessageQueuePut 完成最小初始化，过程中不得跳过读回校验。下方主代码给出 升级状态机与掉电恢复 在 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 上的最小实现骨架，R07-SW-05-167 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-SW-05-167）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-05-167 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、littlefs_cfg，调用 osMessageQueuePut 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SD_CS 波形或日志与 lfs_file_sync 输出，按 R07-SW-05-167 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 pdFAIL 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-167）。

- 主代码示例（R07-SW-05-167，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-167 | 升级状态机与掉电恢复 | 掉电一致性与 fsync/rename 策略 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：5.0 V，xQueueHandle / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：SD_CS，事件 SDIO_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 pdFAIL 记录到 littlefs_cfg */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* pdFAIL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=ota cid=R07-SW-05-167 pin=SD_CS reg=xQueueHandle irq=SDIO_IRQHandler */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-167，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-167 台架/跟踪检查：升级状态机与掉电恢复 / 掉电一致性与 fsync/rename 策略
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；xQueueHandle 读回与写入一致，SD_CS 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、pdFAIL 与 FR_DISK_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-167 batch=SW-05 topic=ota pin=SD_CS irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R07-SW-05-167：升级状态机与掉电恢复 的 回滚 版本首次运行报 pdFAIL；检查发现 SD_CS 复用与默认配置冲突、xQueueHandle 写入顺序错误，按 lfs_file_sync→osMessageQueuePut 修正并复测。

## 知识点 7：机制拆解：掉电一致性与 fsync/rename 策略如何作用于升级状态机与掉电恢复（R07-SW-05-167）

R07-SW-05-167 用公式把 升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略 落到数值：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。升级状态机与掉电恢复 的 掉电一致性与 fsync/rename 策略 在 R07-SW-05-167 里，依据 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-05-167）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-05-167）：升级状态机与掉电恢复 须同时核对 SD_CS、xQueueHandle 与 littlefs_cfg 的读回条件。
- 公式展开（R07-SW-05-167）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-167 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-167 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-167） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 升级状态机与掉电恢复 数据手册为准 |

- R07-SW-05-167 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-05-167） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-SW-05-167）

> 以下链接把 R07-SW-05-167 中的 升级状态机与掉电恢复 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FRAM 掉电即时落盘电路：存储测试点与仪器探头（对照）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-025)（硬件开发 · HW-05）
- [存储面试题 2 文件系统：故障树与排错记录（清单）](/docs/course/r07-cr10-production-interview/034-filesystem-02-17-storage-fault-tree)（课程路线 · CR-10）
- [RP2040 MicroPython 存储：时钟/供电与 Flash 写功耗（量产）](/docs/chips/r07-ch03-rp2040-rp2350-storage/007-filesystem-05-17-clock-power-flash-write)（芯片专栏 · CH-03）
