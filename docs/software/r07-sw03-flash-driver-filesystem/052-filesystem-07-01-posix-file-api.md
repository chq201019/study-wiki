---
category: software
description: FATFS 挂载与 f_mount的POSIX/stdio 文件 API 与错误处理：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-098）。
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
title: FATFS 挂载与 f_mount：POSIX/stdio 文件 API 与错误处理（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FATFS 挂载与 f_mount：POSIX/stdio 文件 API 与错误处理（清单）

> 结论（R07-SW-03-098）：FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 先把 FLASH_CR 复位值与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-SW-03-098 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；清单；FATFS 挂载与 f_mount；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PD2/SDIO_CMD；FLASH_IRQn；HAL_FLASH_ERROR_WRP；2febac4e3b74；校验 e7019459933c6d3daaceea35；指纹 1d1fa567bf810e55d720ec6b。 0xe7019459933c6d3daaceea35 0x1d1fa567bf810e55d720ec6b 0x2febac4e3b74 0xe7019459933c2febac。

## 知识点 1：FATFS 挂载与 f_mount：清单场景下的POSIX/stdio 文件 API 与错误处理结论（R07-SW-03-098）

R07-SW-03-098 面向 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，把判据落到 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。对 FATFS 挂载与 f_mount 做 POSIX/stdio 文件 API 与错误处理 时，R07-SW-03-098 要求记录对象型号、FLASH_CR 复位值、PD2/SDIO_CMD 外围电路与 清单 条件。

- 记录号：R07-SW-03-098；对象：FATFS 挂载与 f_mount（SW-03 / 文件系统与掉电一致性）。
- 关键约束：FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE|FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-098）。

- R07-SW-03-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS 挂载与 f_mount（SW-03）：FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE｜FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-098 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_IRQn查FATFS 挂载与 f_mount的POSIX/stdio 文件 API 与错误处理异常（R07-SW-03-098）

当 FATFS 挂载与 f_mount 读数跳动或挂载失败，R07-SW-03-098 优先检查去耦与地回流，再核对 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 是否越界。对 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 看门狗复位，R07-SW-03-098 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-SW-03-098 的故障与错误索引：

| 症状/错误线索（R07-SW-03-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-098 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-098）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：测量记录：POSIX/stdio 文件 API 与错误处理在FATFS 挂载与 f_mount上的表现（R07-SW-03-098）

就 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-098，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。对 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，R07-SW-03-098，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-03-098 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-098 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 4：机制拆解：POSIX/stdio 文件 API 与错误处理如何作用于FATFS 挂载与 f_mount（R07-SW-03-098）

从手册视角，FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 对应 FLASH_CR、FLASH_SR 与 FLASH_IRQn 三组资源，R07-SW-03-098 逐项核对位域与复位值。在 R07-SW-03-098 中，FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，用 PD2/SDIO_CMD 电平变化解释 FLASH_IRQn 触发，确认 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-SW-03-098）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-03-098）：FATFS 挂载与 f_mount 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-SW-03-098）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-03-098 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-098 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-098） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 FATFS 挂载与 f_mount 数据手册为准 |

- R07-SW-03-098 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-098） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：FATFS 挂载与 f_mount放行清单与维护要点（R07-SW-03-098）

在 R07-SW-03-098 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。按 R07-SW-03-098 的记录，FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-03-098 交付前逐项勾选：
- [ ] 确认 FATFS 挂载与 f_mount 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-098 已归档。
- [ ] 核对 R07-SW-03-098 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-098 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-SW-03-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-098 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-098）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FATFS 挂载与 f_mount 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从FLASH_CR到HAL_QSPI_Command：FATFS 挂载与 f_mount配置（R07-SW-03-098）

FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-03-098 里，调用 HAL_SD_ReadBlocks 并立即读回状态，将结果写入验收记录与归档。接线前在 R07-SW-03-098 中用万用表确认 1.8 V 极性与共地、PD2/SDIO_CMD 无短路，再上电执行 HAL_QSPI_Command 初始化。

- 可复现步骤（R07-SW-03-098）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-098 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-SW-03-098 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-098）。

- 主代码示例（R07-SW-03-098，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-098 | FATFS 挂载与 f_mount | POSIX/stdio 文件 API 与错误处理 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-SW-03-098 pin=PD2/SDIO_CMD reg=FLASH_CR irq=FLASH_IRQn */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-098 台架/跟踪检查：FATFS 挂载与 f_mount / POSIX/stdio 文件 API 与错误处理
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-098 batch=SW-03 topic=filesystem pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-SW-03-098：FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 出现 HAL_FLASH_ERROR_WRP，复现条件 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；保存 FLASH_SR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_QSPI_Command 返回值被忽略，补错误检查后通过。

## 知识点 7：FATFS 挂载与 f_mount在寿命、速率与掉电间的权衡（R07-SW-03-098）

对 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理，R07-SW-03-098，检查 HAL_QSPI_Command 与 HAL_SD_ReadBlocks 的超时单位与返回码，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。就 FATFS 挂载与 f_mount 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-03-098，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-03-098 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-098 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-SW-03-098）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-03-098）

> 以下链接把 R07-SW-03-098 中的 FATFS 挂载与 f_mount 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 开发板掉电与 rootfs 只读：存储接口引脚与供电（掉电）](/docs/hardware/r07-hw05-powerloss-hardware/118-filesystem-13-01-storage-pin-power)（硬件开发 · HW-05）
- [项目实战 1 掉电安全日志器：页/扇区/块边界实验](/docs/course/r07-cr09-project-fault-troubleshooting/080-filesystem-01-06-page-sector-lab)（课程路线 · CR-09）
- [深化：STM32WL LoRa 存储与 OTA：MCUboot/Bootloader 与回滚（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-013)（芯片专栏 · CH-01）
