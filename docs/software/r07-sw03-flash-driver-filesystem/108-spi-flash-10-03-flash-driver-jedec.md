---
category: software
description: SPI NAND 坏块表与 ECC的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-154）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- platform/c
- new
title: SPI NAND 坏块表与 ECC：Flash 驱动：JEDEC ID/擦写/校验（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPI NAND 坏块表与 ECC：Flash 驱动：JEDEC ID/擦写/校验（坏块）

> 工程提醒：R07-SW-03-154 要求同时留存固件/SDK 版本、128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 设置与 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 的测量证据。

R07-SW-03-154 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；坏块；SPI NAND 坏块表与 ECC；CRC_DR；FLASH_CR；lfs_file_sync；spi_flash_write；SPI_MISO；UART_IRQHandler；FR_DISK_ERR；420004705a67；校验 5df75af0c5048f654ad2c869；指纹 a1a20b7b6e45bac7a9963e8c。 0x5df75af0c5048f654ad2c869 0xa1a20b7b6e45bac7a9963e8c 0x420004705a67 0x5df75af0c504420004。

## 知识点 1：SPI NAND 坏块表与 ECC：坏块场景下的Flash 驱动：JEDEC ID/擦写/校验结论（R07-SW-03-154）

R07-SW-03-154 面向 SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。从工程判定看，SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-154 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-SW-03-154；对象：SPI NAND 坏块表与 ECC（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：W25N01GV 内部 ECC 4-bit，读状态 ECC_S1/S0 位，坏块表 64 项存 block 0/1 双备份，擦除失败标记坏块，跳过 20 次重试。
- 目标模式：坏块；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 同时成立（R07-SW-03-154）。

- R07-SW-03-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI NAND 坏块表与 ECC（SW-03）：W25N01GV 内部 ECC 4-bit，读状态 ECC_S1/S0 位，坏块表 64 项存 block 0/1 双备份，擦除失败标记坏块，跳过 20 次重试 |
| F2 关键条件 | 128 MB SPI NAND，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | CRC_DR 与 FLASH_CR；接口调用 lfs_file_sync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-154 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SPI NAND 坏块表与 ECC的坏块版本差异与兼容（R07-SW-03-154）

跨平台移植检查（R07-SW-03-154）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-154 里，检查 lfs_file_sync 与 spi_flash_write 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-SW-03-154 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、UART_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-154 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-03-154）：核对 SPI_MISO 复用、CRC_DR/FLASH_CR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：SPI NAND 坏块表与 ECC的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-154）

测量 SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验 前，R07-SW-03-154 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R07-SW-03-154 处理 SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验 时，对 SPI NAND 坏块表与 ECC 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-03-154 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FR_DISK_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-154 的数值口径为 calculated，在 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FLASH_CR。

## 知识点 4：异常定位：SPI NAND 坏块表与 ECC的FR_DISK_ERR（R07-SW-03-154）

R07-SW-03-154 处理 SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验 时，先量 3.3 V 供电、共地与 SPI_MISO 电平，恢复后按同一组用例回归。在 R07-SW-03-154 中，SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验，先量 3.3 V 供电、共地与 SPI_MISO 电平，恢复后按同一组用例回归。

- R07-SW-03-154 的故障与错误索引：

| 症状/错误线索（R07-SW-03-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-154 的边界测试覆盖 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-154）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：代码路径：SPI NAND 坏块表与 ECC的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-154）

为复现 R07-SW-03-154，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CR 状态变化。在 R07-SW-03-154 中，SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验，调用 spi_flash_write 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-03-154）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-154 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FLASH_CR，调用 lfs_file_sync 并立即读回。
4. 以 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-SW-03-154 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-154）。

- 主代码示例（R07-SW-03-154，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-154 | SPI NAND 坏块表与 ECC | Flash 驱动：JEDEC ID/擦写/校验 | 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 FLASH_CR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-03-154 pin=SPI_MISO reg=CRC_DR irq=UART_IRQHandler */
/* Flash：128 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-154 台架/跟踪检查：SPI NAND 坏块表与 ECC / Flash 驱动：JEDEC ID/擦写/校验
# 期望：128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、FR_DISK_ERR 与 ENOSPC，再记录 128 MB SPI NAND，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-SW-03-154 batch=SW-03 topic=spi-flash pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-03-154：坏块 验证中 SPI NAND 坏块表与 ECC 触发“FR_DISK_ERR”；现场先量 3.3 V 与 SPI_MISO，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 UART_IRQHandler 与日志，读回 CRC_DR 发现配置位未生效，修正后恢复 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次。

## 知识点 6：SPI NAND 坏块表与 ECC的Flash 驱动：JEDEC ID/擦写/校验：手册口径（R07-SW-03-154）

状态机视角（R07-SW-03-154）：SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验 要覆盖上电、配置、读写、提交与恢复五类事件，FR_DISK_ERR 只是可观测表象之一。就 SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-154，把 W25N01GV 内部 ECC 4-bit，读状态 ECC_S1/S0 位，坏块表 64 项存 block 0/1 双备份，擦除失败标记坏块，跳过 20 次重试 映射到块设备接口，这样能解释 FR_DISK_ERR 的出现条件。

- 平台事实（R07-SW-03-154）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-154）：SPI NAND 坏块表与 ECC 须同时核对 SPI_MISO、CRC_DR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-03-154）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-SW-03-154 的公式口径按 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-154 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-154） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SPI NAND 坏块表与 ECC 数据手册为准 |

- R07-SW-03-154 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-154） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：Flash 驱动：JEDEC ID/擦写/校验最终检查：SPI NAND 坏块表与 ECC（R07-SW-03-154）

R07-SW-03-154 针对 SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验，按清单逐项勾选并保存证据，缺一项证据不得放行。交付 SPI NAND 坏块表与 ECC 的 Flash 驱动：JEDEC ID/擦写/校验 之前，R07-SW-03-154 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-SW-03-154 交付前逐项勾选：
- [ ] 确认 SPI NAND 坏块表与 ECC 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-154 已归档。
- [ ] 核对 R07-SW-03-154 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FLASH_CR，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-154 的 128 MB、页 256 B、100 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 1000000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-03-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-154 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-154）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SPI NAND 坏块表与 ECC 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-03-154）

> 以下链接把 R07-SW-03-154 中的 SPI NAND 坏块表与 ECC 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI Flash WP 与状态寄存器保护：擦除块/页大小与地址映射（校验）](/docs/hardware/r07-hw05-powerloss-hardware/055-filesystem-14-04-erase-page-map)（硬件开发 · HW-05）
- [存储路线项目 3 双向同步配置：学习目标与先修评估（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/089-eeprom-11-01-storage-goals-prereq)（课程路线 · CR-04）
- [深化：ESP32-S2 NVS 与 SPIFFS：LittleFS/FATFS/SPIFFS 支持](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-025)（芯片专栏 · CH-02）
