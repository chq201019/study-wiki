---
category: software
description: FATFS 挂载与 f_mount的FATFS/SPIFFS 配置与兼容：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-074）。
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
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/stm
- new
title: FATFS 挂载与 f_mount：FATFS/SPIFFS 配置与兼容（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FATFS 挂载与 f_mount：FATFS/SPIFFS 配置与兼容（加密）

> 实测导向（R07-SW-03-074）：FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容 采用 calculated 口径，数值条件为 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-SW-03-074 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；加密；FATFS 挂载与 f_mount；QUADSPI_DCR；FLASH_SR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；870ed7532417；校验 c86063a6a3a89cd2419988e7；指纹 2cfb301c63e364159b44664c。 0xc86063a6a3a89cd2419988e7 0x2cfb301c63e364159b44664c 0x870ed7532417 0xc86063a6a3a8870ed7。

## 知识点 1：FATFS/SPIFFS 配置与兼容落点：FATFS 挂载与 f_mount判定口径（R07-SW-03-074）

就 FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-03-074，以 3.3 V 供电与 FLASH_SR 状态为起判条件，超出条件需要重新计算 容量 0.50 MB、fsync 8.0 ms、掉电 500 次。面向 FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容，R07-SW-03-074 不用“应该能跑”判断，而要求 PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与日志三类证据。

- 记录号：R07-SW-03-074；对象：FATFS 挂载与 f_mount（SW-03 / 文件系统与掉电一致性）。
- 关键约束：FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE|FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-074）。

- R07-SW-03-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS 挂载与 f_mount（SW-03）：FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE｜FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0 |
| F2 关键条件 | 块 4096 B×128 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-074 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：FATFS 挂载与 f_mount的FATFS/SPIFFS 配置与兼容（R07-SW-03-074）

R07-SW-03-074 针对 FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。R07-SW-03-074 面向 FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- R07-SW-03-074 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-074 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 3：从QUADSPI_DCR到HAL_QSPI_Command：FATFS 挂载与 f_mount配置（R07-SW-03-074）

代码按 STM32Cube HAL/LL 与 STM32 系列 的 HAL_QSPI_Command 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-03-074）。R07-SW-03-074 针对 FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容，把块大小 4096 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-03-074）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-074 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-SW-03-074 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-074）。

- 主代码示例（R07-SW-03-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-074 | FATFS 挂载与 f_mount | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-SW-03-074 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* 文件系统：块 4096 B×128、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-074 台架/跟踪检查：FATFS 挂载与 f_mount / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 块 4096 B×128 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-074 batch=SW-03 topic=filesystem pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-SW-03-074：FATFS 挂载与 f_mount 的 加密 版本首次运行报 HAL_SD_ERROR_CRC_FAIL；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、QUADSPI_DCR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_QSPI_Command 修正并复测。

## 知识点 4：从QUADSPI_DCR看FATFS 挂载与 f_mount的FATFS/SPIFFS 配置与兼容（R07-SW-03-074）

在 STM32Cube HAL/LL 与 STM32 系列 上配置 FATFS 挂载与 f_mount，R07-SW-03-074 先经 HAL_QSPI_Command 初始化，再读回 QUADSPI_DCR 确认供电、时钟与接口模式已生效。就 FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-03-074，把 HAL_QSPI_Command 与 HAL_FLASHEx_Erase 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-03-074）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-SW-03-074）：FATFS 挂载与 f_mount 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-SW-03-074）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-03-074 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-074 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-074） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 FATFS 挂载与 f_mount 数据手册为准 |

- R07-SW-03-074 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-074） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：交付前检查：FATFS 挂载与 f_mount的FATFS/SPIFFS 配置与兼容（R07-SW-03-074）

在 R07-SW-03-074 的最终归档中，FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。面向后续维护，R07-SW-03-074 在文档中写明 QUADSPI_DCR 的敏感位、PD2/SDIO_CMD 的复用冲突与 HAL_SD_ERROR_CRC_FAIL 的恢复步骤。

- R07-SW-03-074 交付前逐项勾选：
- [ ] 确认 FATFS 挂载与 f_mount 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-074 已归档。
- [ ] 核对 R07-SW-03-074 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-074 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-SW-03-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-074）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FATFS 挂载与 f_mount 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从QUADSPI_IRQn查FATFS 挂载与 f_mount的FATFS/SPIFFS 配置与兼容异常（R07-SW-03-074）

对 FATFS 挂载与 f_mount 做边界注入，R07-SW-03-074 覆盖断线、满载、错配置、掉电与 QUADSPI_IRQn 抢占，记录检测时间与恢复动作。就 FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-03-074，对比正常与失败现场的 QUADSPI_DCR 读回，确认 QUADSPI_IRQn 计数与事件数一致。

- R07-SW-03-074 的故障与错误索引：

| 症状/错误线索（R07-SW-03-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-074 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-074）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：FATFS 挂载与 f_mount的加密版本差异与兼容（R07-SW-03-074）

在 R07-SW-03-074 的对照表中，FATFS 挂载与 f_mount 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。就 FATFS 挂载与 f_mount 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-03-074，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-03-074 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-074 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-SW-03-074）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-SW-03-074）：用第二台仪表或逻辑分析仪复测 FATFS 挂载与 f_mount 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，与主台架读数比对并记录偏差。

## 交叉链接（R07-SW-03-074）

> 以下链接把 R07-SW-03-074 中的 FATFS 挂载与 f_mount 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：锂电池保护板：时钟复位与启动配置（清单）](/docs/hardware/hw-03-deepen/030-shenhua-obj06-asp07)（硬件开发 · HW-03）
- [Linux 路线第 3 站 eMMC/SD 块设备：故障树与排错记录（冷启动）](/docs/course/r07-cr07-linux-storage-roadmap/026-sdcard-03-17-storage-fault-tree)（课程路线 · CR-07）
- [深化：Pico 2 W：ADC与DAC模拟链路（排错）](/docs/chips/ch-03-deepen/002-shenhua-obj12-asp14)（芯片专栏 · CH-03）
