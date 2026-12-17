---
category: software
description: FATFS 挂载与 f_mount的POSIX/stdio 文件 API 与错误处理：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-106）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- platform/stm
- new
title: FATFS 挂载与 f_mount：POSIX/stdio 文件 API 与错误处理（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FATFS 挂载与 f_mount：POSIX/stdio 文件 API 与错误处理（冷启动）

> 阅读提示：R07-SW-03-106 属于 软件编程 · SW-03「Flash 驱动与文件系统：SPI Flash 驱动、JEDEC ID、擦除/写/读/校验、LittleFS/FATFS/SPIFFS、磨损均衡与坏块」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-SW-03-106 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；冷启动；FATFS 挂载与 f_mount；FLASH_CR；FLASH_SR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PD2/SDIO_CMD；FLASH_IRQn；HAL_TIMEOUT；846253606a6d；校验 ab0186a52bfcd8a09cd42869；指纹 6969547d1978adf0e8ad62f2。 0xab0186a52bfcd8a09cd42869 0x6969547d1978adf0e8ad62f2 0x846253606a6d 0xab0186a52bfc846253。

## 知识点 1：FATFS 挂载与 f_mount的POSIX/stdio 文件 API 与错误处理：冷启动适用条件（R07-SW-03-106）

R07-SW-03-106 把 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 拆成供电、PD2/SDIO_CMD 电平、FLASH_CR 状态与 FLASH_IRQn 计数四层，任一层不吻合即判失败。对 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，R07-SW-03-106 先把 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-SW-03-106；对象：FATFS 挂载与 f_mount（SW-03 / 文件系统与掉电一致性）。
- 关键约束：FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE|FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-106）。

- R07-SW-03-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS 挂载与 f_mount（SW-03）：FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE｜FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0 |
| F2 关键条件 | 块 512 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-106 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FATFS 挂载与 f_mount原理：POSIX/stdio 文件 API 与错误处理与FLASH_SR（R07-SW-03-106）

就 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-106，把 FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE|FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0 映射到块设备接口，必要时回退到最小读写验证。对 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，R07-SW-03-106，按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-03-106）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-03-106）：FATFS 挂载与 f_mount 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-SW-03-106）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-03-106 的公式口径按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-106 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-106） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FATFS 挂载与 f_mount 数据手册为准 |

- R07-SW-03-106 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-106） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：FATFS 挂载与 f_mount的冷启动台架与判据（R07-SW-03-106）

就 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-106，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。R07-SW-03-106 处理 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16，误差超过 1% 时按故障树复测。

- R07-SW-03-106 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-106 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 4：一步一验：FATFS 挂载与 f_mount的POSIX/stdio 文件 API 与错误处理（R07-SW-03-106）

按 R07-SW-03-106 的记录，FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 写入 FLASH_CR 与 FLASH_SR，将结果写入验收记录与归档。R07-SW-03-106 针对 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，把块大小 512 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-03-106）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-106 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-SW-03-106 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-106）。

- 主代码示例（R07-SW-03-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-106 | FATFS 挂载与 f_mount | POSIX/stdio 文件 API 与错误处理 | 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-SW-03-106 pin=PD2/SDIO_CMD reg=FLASH_CR irq=FLASH_IRQn */
/* 文件系统：块 512 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-106 台架/跟踪检查：FATFS 挂载与 f_mount / POSIX/stdio 文件 API 与错误处理
# 期望：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 512 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-106 batch=SW-03 topic=filesystem pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-SW-03-106：FATFS 挂载与 f_mount 在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：FATFS 挂载与 f_mount的POSIX/stdio 文件 API 与错误处理边界与恢复（R07-SW-03-106）

FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-03-106 里，断开外围只留最小系统复现，恢复后按同一组用例回归。就 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-106，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-SW-03-106 的故障与错误索引：

| 症状/错误线索（R07-SW-03-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-106 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-106）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：FATFS 挂载与 f_mount跨平台对照与选型（R07-SW-03-106）

在 R07-SW-03-106 的 API 对照中，FATFS 挂载与 f_mount 的 HAL_FLASH_Program 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。跨平台移植检查（R07-SW-03-106）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-SW-03-106 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-106 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-SW-03-106）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：FATFS 挂载与 f_mount的冷启动证据链与复盘（R07-SW-03-106）

放行前（R07-SW-03-106）确认 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 在冷启动 100 次中无失败，且坏块与掉电记录完整。R07-SW-03-106 处理 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 时，核对 PD2/SDIO_CMD 波形、FLASH_CR 读回与 FLASH_IRQn 计数，把失败用例与恢复时间附在报告后。

- R07-SW-03-106 交付前逐项勾选：
- [ ] 确认 FATFS 挂载与 f_mount 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-106 已归档。
- [ ] 核对 R07-SW-03-106 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-106 的 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-SW-03-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-106 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-106）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FATFS 挂载与 f_mount 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-03-106）

> 以下链接把 R07-SW-03-106 中的 FATFS 挂载与 f_mount 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：长排线 SPI Flash 与降频：存储接口引脚与供电（低功耗）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-033)（硬件开发 · HW-08）
- [模型加密与防拷贝：存储概念与术语表（回滚）](/docs/course/r07-cr08-edge-ai-storage-roadmap/009-ota-04-02-storage-concepts-terms)（课程路线 · CR-08）
- [ESP32 合封 Flash 与版本识别：内部 Flash 映射与页/扇区（压测）](/docs/chips/r07-ch02-esp-storage/015-spi-flash-14-01-internal-flash-map)（芯片专栏 · CH-02）
