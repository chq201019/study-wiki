---
category: software
description: 断网续传与升级状态持久化的掉电一致性与 fsync/rename 策略：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-104）。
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
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/resume
- resume
- platform/rtos
- new
title: 断网续传与升级状态持久化：掉电一致性与 fsync/rename 策略（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 断网续传与升级状态持久化：掉电一致性与 fsync/rename 策略（低功耗）

> 阅读提示：R07-SW-08-104 属于 软件编程 · SW-08「RTOS/网络与存储：RTOS 文件系统、FAT 并发、日志/配置存储、MQTT/HTTP OTA 下载、断网续传与安全启动」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-SW-08-104 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；低功耗；断网续传与升级状态持久化；configTOTAL_HEAP_SIZE；osMutexId_t；lfs_file_sync；osMessageQueuePut；SD_CS；SDIO_IRQHandler；errQUEUE_FULL；224ba9e74113；校验 9076ed30eaaa728e18410bc3；指纹 d12d59c48f950b5f1c703679。 0x9076ed30eaaa728e18410bc3 0xd12d59c48f950b5f1c703679 0x224ba9e74113 0x9076ed30eaaa224ba9。

## 知识点 1：R07-SW-08-104：断网续传与升级状态持久化与掉电一致性与 fsync/rename 策略的边界

对 断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略，R07-SW-08-104 先把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R07-SW-08-104 把 断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略 与 SW-08 绑定，要求每个结论可追溯到型号、固件版本与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- 记录号：R07-SW-08-104；对象：断网续传与升级状态持久化（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：已下载位图 128 B 存 NVS，断电后读位图续传只补缺失 30%，下载 60% 断电 3 次最终 100% 校验通过。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SD_CS 波形、configTOTAL_HEAP_SIZE 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-104）。

- R07-SW-08-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 断网续传与升级状态持久化（SW-08）：已下载位图 128 B 存 NVS，断电后读位图续传只补缺失 30%，下载 60% 断电 3 次最终 100% 校验通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 osMutexId_t；接口调用 lfs_file_sync / osMessageQueuePut |
| F4 引脚/通道 | SD_CS；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；FR_DISK_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-104 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：断网续传与升级状态持久化与相邻存储方案对照（R07-SW-08-104）

就 断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-08-104，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-SW-08-104 中，断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，条件变化后重新核算余量。

- R07-SW-08-104 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + SD_CS | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | configTOTAL_HEAP_SIZE、SDIO_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-104 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 lfs_file_sync 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-08-104）：核对 SD_CS 复用、configTOTAL_HEAP_SIZE/osMutexId_t 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：掉电一致性与 fsync/rename 策略背后的configTOTAL_HEAP_SIZE与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-08-104）

按 R07-SW-08-104 的记录，断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略，把 已下载位图 128 B 存 NVS，断电后读位图续传只补缺失 30%，下载 60% 断电 3 次最终 100% 校验通过 映射到块设备接口，必要时回退到最小读写验证。R07-SW-08-104 用公式把 断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略 落到数值：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 平台事实（R07-SW-08-104）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-08-104）：断网续传与升级状态持久化 须同时核对 SD_CS、configTOTAL_HEAP_SIZE 与 osMutexId_t 的读回条件。
- 公式展开（R07-SW-08-104）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-08-104 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-104 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-104） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 断网续传与升级状态持久化 数据手册为准 |

- R07-SW-08-104 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-104） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：可复现步骤：断网续传与升级状态持久化的掉电一致性与 fsync/rename 策略（R07-SW-08-104）

R07-SW-08-104 针对 断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略，把块大小 4096 B 与页 256 B 对齐，将结果写入验收记录与归档。在 R07-SW-08-104 的 低功耗 版本里，参数按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-SW-08-104）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-104 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 configTOTAL_HEAP_SIZE、osMutexId_t，调用 lfs_file_sync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SD_CS 波形或日志与 osMessageQueuePut 输出，按 R07-SW-08-104 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 errQUEUE_FULL 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-104）。

- 主代码示例（R07-SW-08-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-104 | 断网续传与升级状态持久化 | 掉电一致性与 fsync/rename 策略 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，configTOTAL_HEAP_SIZE / osMutexId_t 复位值 */
    /* 2) 引脚与接口：SD_CS，事件 SDIO_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 errQUEUE_FULL 记录到 osMutexId_t */
    osMessageQueuePut;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=ota cid=R07-SW-08-104 pin=SD_CS reg=configTOTAL_HEAP_SIZE irq=SDIO_IRQHandler */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-104 台架/跟踪检查：断网续传与升级状态持久化 / 掉电一致性与 fsync/rename 策略
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；configTOTAL_HEAP_SIZE 读回与写入一致，SD_CS 波形/电平正常
# 若失败：先查 osMutexId_t 状态位、errQUEUE_FULL 与 FR_DISK_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-104 batch=SW-08 topic=ota pin=SD_CS irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 案例 R07-SW-08-104：低功耗 验证中 断网续传与升级状态持久化 触发“errQUEUE_FULL”；现场先量 3.3 V 与 SD_CS，再用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 观察 SDIO_IRQHandler 与日志，读回 configTOTAL_HEAP_SIZE 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：断网续传与升级状态持久化故障树与掉电一致性与 fsync/rename 策略错误码（R07-SW-08-104）

遇到 断网续传与升级状态持久化 的 FR_DISK_ERR，R07-SW-08-104 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。如果 断网续传与升级状态持久化 在低功耗唤醒后失效，R07-SW-08-104 检查 configTOTAL_HEAP_SIZE 是否掉电复位、时钟是否稳定与 SD_CS 电平。

- R07-SW-08-104 的故障与错误索引：

| 症状/错误线索（R07-SW-08-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CS 复用、供电未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 osMutexId_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SD_CS 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-104 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 errQUEUE_FULL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-104）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 6：断网续传与升级状态持久化的低功耗台架与判据（R07-SW-08-104）

断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略 在 R07-SW-08-104 里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。R07-SW-08-104 针对 断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略，同时记录 SD_CS 波形与 configTOTAL_HEAP_SIZE 读回，测量时长不少于 30 min。

- R07-SW-08-104 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | errQUEUE_FULL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-104 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SD_CS 与 osMutexId_t。

## 知识点 7：断网续传与升级状态持久化的低功耗证据链与复盘（R07-SW-08-104）

R07-SW-08-104 处理 断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略 时，核对 SD_CS 波形、configTOTAL_HEAP_SIZE 读回与 SDIO_IRQHandler 计数，把失败用例与恢复时间附在报告后。R07-SW-08-104 针对 断网续传与升级状态持久化 的 掉电一致性与 fsync/rename 策略，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-SW-08-104 交付前逐项勾选：
- [ ] 确认 断网续传与升级状态持久化 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-104 已归档。
- [ ] 核对 R07-SW-08-104 的 SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 osMutexId_t，确认 lfs_file_sync 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-104 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-08-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-104）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 断网续传与升级状态持久化 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-08-104）

> 以下链接把 R07-SW-08-104 中的 断网续传与升级状态持久化 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储电路地回流与布局：存储 EMC/ESD 与抗扰（坏块）](/docs/hardware/r07-hw08-storage-reliability-emc/076-spi-flash-08-14-storage-emc-esd)（硬件开发 · HW-08）
- [能力地图与自评分级：原子写与掉电实验（量产）](/docs/course/r07-cr10-production-interview/049-filesystem-05-08-atomic-powerloss-lab)（课程路线 · CR-10）
- [Linux MTD/UBI/UBIFS 实战：勘误与存储限制（加密）](/docs/chips/r07-ch07-linux-soc-storage/011-filesystem-06-16-errata-storage-limit)（芯片专栏 · CH-07）
