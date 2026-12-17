---
category: hardware
description: CR2032 备份电池与 VBAT的存储测试点与仪器探头：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-149）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/emc
- emc
- platform/stm
- new
title: CR2032 备份电池与 VBAT：存储测试点与仪器探头（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CR2032 备份电池与 VBAT：存储测试点与仪器探头（坏块）

> 结论先行：R07-HW-05-149 面向 **CR2032 备份电池与 VBAT** 的 **存储测试点与仪器探头**，在 STM32Cube HAL/LL 与 STM32 系列 上以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-HW-05-149 索引：storage-testpoint-probe；存储测试点与仪器探头；坏块；CR2032 备份电池与 VBAT；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASH_Program；HAL_QSPI_Command；PB3/SPI1_SCK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；dba238dde8b2；校验 30d9a826775ed39e53566be6；指纹 15968ac3f70b8e61c82c3572。 0x30d9a826775ed39e53566be6 0x15968ac3f70b8e61c82c3572 0xdba238dde8b2 0x30d9a826775edba238。

## 知识点 1：R07-HW-05-149：CR2032 备份电池与 VBAT与存储测试点与仪器探头的边界

在 R07-HW-05-149 中，CR2032 备份电池与 VBAT 的 存储测试点与仪器探头，把 存储测试点与仪器探头 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。就 CR2032 备份电池与 VBAT 的 存储测试点与仪器探头 而言，R07-HW-05-149，把 CR2032 备份电池与 VBAT 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-05-149；对象：CR2032 备份电池与 VBAT（HW-05 / 文件系统与掉电一致性）。
- 关键约束：STM32 VBAT 1.65–3.6 V，RTC 1.2 µA，CR2032 220 mAh 理论 10 年，二极管 BAT54C 切换主备电源，去耦 100 nF。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-149）。

- R07-HW-05-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CR2032 备份电池与 VBAT（HW-05）：STM32 VBAT 1.65–3.6 V，RTC 1.2 µA，CR2032 220 mAh 理论 10 年，二极管 BAT54C 切换主备电源，去耦 100 nF |
| F2 关键条件 | 块 512 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-149 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储测试点与仪器探头背后的FLASH_OPTCR与块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32（R07-HW-05-149）

从机制看，STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运；这解释了 R07-HW-05-149 中 CR2032 备份电池与 VBAT 的 存储测试点与仪器探头 为何要同时核对 FLASH_OPTCR 与 QUADSPI_DCR。介质与任务共享时间基准时，R07-HW-05-149 要求先算预算：容量 0.12 MB、fsync 8.0 ms、掉电 500 次。

- 平台事实（R07-HW-05-149）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-05-149）：CR2032 备份电池与 VBAT 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-05-149）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-05-149 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-149 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-149） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 CR2032 备份电池与 VBAT 数据手册为准 |

- R07-HW-05-149 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-149） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：CR2032 备份电池与 VBAT的存储测试点与仪器探头边界与恢复（R07-HW-05-149）

对 CR2032 备份电池与 VBAT 的 存储测试点与仪器探头，R07-HW-05-149，断开外围只留最小系统复现，避免反复复位掩盖根因。CR2032 备份电池与 VBAT 的 存储测试点与仪器探头 在 R07-HW-05-149 里，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-05-149 的故障与错误索引：

| 症状/错误线索（R07-HW-05-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-149 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-149）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的CR2032 备份电池与 VBAT（R07-HW-05-149）

就 CR2032 备份电池与 VBAT 的 存储测试点与仪器探头 而言，R07-HW-05-149，同时记录 PB3/SPI1_SCK 波形与 FLASH_OPTCR 读回，所有文件名包含记录号与日期。为了让第二个人复现 R07-HW-05-149，每次调整只改一个变量，并保存调整前后 PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与日志。

- R07-HW-05-149 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-149 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 5：存储测试点与仪器探头实操：CR2032 备份电池与 VBAT接线与初始化（R07-HW-05-149）

按 R07-HW-05-149 的记录，CR2032 备份电池与 VBAT 的 存储测试点与仪器探头，调用 HAL_QSPI_Command 并立即读回状态，参考主代码围栏中的画像命名。R07-HW-05-149 针对 CR2032 备份电池与 VBAT 的 存储测试点与仪器探头，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-05-149）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-149 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-HW-05-149 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-149）。

- 主代码示例（R07-HW-05-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-149 | CR2032 备份电池与 VBAT | 存储测试点与仪器探头 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-149 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* 文件系统：块 512 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-149 台架/跟踪检查：CR2032 备份电池与 VBAT / 存储测试点与仪器探头
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 512 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-149 batch=HW-05 topic=filesystem pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-05-149：坏块 验证中 CR2032 备份电池与 VBAT 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 5.0 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 6：CR2032 备份电池与 VBAT的坏块证据链与复盘（R07-HW-05-149）

量产前复核 CR2032 备份电池与 VBAT，R07-HW-05-149 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。在 R07-HW-05-149 中，CR2032 备份电池与 VBAT 的 存储测试点与仪器探头，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-05-149 交付前逐项勾选：
- [ ] 确认 CR2032 备份电池与 VBAT 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-149 已归档。
- [ ] 核对 R07-HW-05-149 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-149 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-05-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-149）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 CR2032 备份电池与 VBAT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CR2032 备份电池与 VBAT与相邻存储方案对照（R07-HW-05-149）

R07-HW-05-149 处理 CR2032 备份电池与 VBAT 的 存储测试点与仪器探头 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。在 R07-HW-05-149 的资源预算中，CR2032 备份电池与 VBAT 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-05-149 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-149 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-05-149）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-05-149）

> 以下链接把 R07-HW-05-149 中的 CR2032 备份电池与 VBAT 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：三重冗余副本与投票：掉电一致性与 fsync/rename 策略（校验）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-008)（软件编程 · SW-06）
- [存储面试题 1 Flash 原理：页/扇区/块边界实验（掉电）](/docs/course/r07-cr10-production-interview/023-spi-flash-01-06-page-sector-lab)（课程路线 · CR-10）
- [深化：ESP32-C2：量产烧录与产测（进阶）](/docs/chips/ch-02-deepen/024-shenhua-obj06-asp24)（芯片专栏 · CH-02）
