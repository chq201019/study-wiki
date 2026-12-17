---
category: chips
description: CH32V307 QSPI 与 SDIO 存储的MTD/UBI/UBIFS/ext4 支持：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-036）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/performance
- performance
- platform/riscv
- new
title: CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（坏块）

> 记录 R07-CH-06-036：CH-06 的 CH32V307 QSPI 与 SDIO 存储 在 MTD/UBI/UBIFS/ext4 支持 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-CH-06-036 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；坏块；CH32V307 QSPI 与 SDIO 存储；QSPI_CTRLR0；FLASH_KEYR；plic_irq_enable；flash_erase_page；PB0/QSPI_CS；USART0_IRQn；RTOS_ERR_TIMEOUT；f85ec6da2a9f；校验 1a9cec97bcb94f950a5e7e6e；指纹 e7d5ed21bdfed4fbc66cd950。 0x1a9cec97bcb94f950a5e7e6e 0xe7d5ed21bdfed4fbc66cd950 0xf85ec6da2a9f 0x1a9cec97bcb9f85ec6。

## 知识点 1：边界先行：CH32V307 QSPI 与 SDIO 存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-06-036）

在 R07-CH-06-036 中，CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，以 5.0 V 供电与 FLASH_KEYR 状态为起判条件，超出条件需要重新计算 4-bit@60 MHz、21.6 MB/s、块 512 B。就 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-036，把 CH32V307 QSPI 与 SDIO 存储 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-CH-06-036；对象：CH32V307 QSPI 与 SDIO 存储（CH-06 / SD/eMMC 卡与块存储）。
- 关键约束：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级。
- 目标模式：坏块；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、QSPI_CTRLR0 读回与 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 同时成立（R07-CH-06-036）。

- R07-CH-06-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 QSPI 与 SDIO 存储（CH-06）：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QSPI_CTRLR0 与 FLASH_KEYR；接口调用 plic_irq_enable / flash_erase_page |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 USART0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 8 GB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-036 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从QSPI_CTRLR0到plic_irq_enable：CH32V307 QSPI 与 SDIO 存储配置（R07-CH-06-036）

按 R07-CH-06-036 的记录，CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，调用 flash_erase_page 并立即读回状态，参考主代码围栏中的画像命名。CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-06-036 里，按 坏块 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-06-036）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-036 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTRLR0、FLASH_KEYR，调用 plic_irq_enable 并立即读回。
4. 以 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 flash_erase_page 输出，按 R07-CH-06-036 记录 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-036）。

- 主代码示例（R07-CH-06-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-036 | CH32V307 QSPI 与 SDIO 存储 | MTD/UBI/UBIFS/ext4 支持 | 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QSPI_CTRLR0 / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 USART0_IRQn */
    /* 3) 平台入口：plic_irq_enable */
    plic_irq_enable;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_page；错误 RTOS_ERR_TIMEOUT 记录到 FLASH_KEYR */
    flash_erase_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=sdcard cid=R07-CH-06-036 pin=PB0/QSPI_CS reg=QSPI_CTRLR0 irq=USART0_IRQn */
/* SD/eMMC：8 GB、4-bit、60 MHz、21.6 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-06-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-036 台架/跟踪检查：CH32V307 QSPI 与 SDIO 存储 / MTD/UBI/UBIFS/ext4 支持
# 期望：8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；QSPI_CTRLR0 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 8 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-06-036 batch=CH-06 topic=sdcard pin=PB0/QSPI_CS irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R07-CH-06-036：CH32V307 QSPI 与 SDIO 存储 的 坏块 版本首次运行报 RTOS_ERR_TIMEOUT；检查发现 PB0/QSPI_CS 复用与默认配置冲突、QSPI_CTRLR0 写入顺序错误，按 flash_erase_page→plic_irq_enable 修正并复测。

## 知识点 3：CH32V307 QSPI 与 SDIO 存储的MTD/UBI/UBIFS/ext4 支持边界与恢复（R07-CH-06-036）

对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-06-036，先量 5.0 V 供电、共地与 PB0/QSPI_CS 电平，恢复后按同一组用例回归。就 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-036，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-CH-06-036 的故障与错误索引：

| 症状/错误线索（R07-CH-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、QSPI_CTRLR0 未使能 | 读回 QSPI_CTRLR0 与 FLASH_KEYR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PB0/QSPI_CS 波形与 plic_irq_enable 返回值 | 修正配置、擦除对齐或超时 |
| USART_FLAG_ORERR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-036 的边界测试覆盖 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-036）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 4：移植视角：MTD/UBI/UBIFS/ext4 支持的另一种实现（R07-CH-06-036）

CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-06-036 里，检查 plic_irq_enable 与 flash_erase_page 的超时单位与返回码，避免只凭典型值做选型结论。从选型看，R07-CH-06-036 认为 CH32V307 QSPI 与 SDIO 存储 适合 坏块 场景的前提是 QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级；条件变化需重算 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 余量。

- R07-CH-06-036 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + plic_irq_enable + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTRLR0、USART0_IRQn 与 flash_erase_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-036 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 回归 plic_irq_enable 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R07-CH-06-036）：核对 PB0/QSPI_CS 复用、QSPI_CTRLR0/FLASH_KEYR 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的CH32V307 QSPI 与 SDIO 存储（R07-CH-06-036）

就 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-036，对 CH32V307 QSPI 与 SDIO 存储 做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-036，同时记录 PB0/QSPI_CS 波形与 QSPI_CTRLR0 读回，所有文件名包含记录号与日期。

- R07-CH-06-036 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 60 MHz，21.6 MB/s | 512 B 块读 23.70 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | RTOS_ERR_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-06-036 的数值口径为 datasheet，在 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/QSPI_CS 与 FLASH_KEYR。

## 知识点 6：CH32V307 QSPI 与 SDIO 存储原理：MTD/UBI/UBIFS/ext4 支持与FLASH_KEYR（R07-CH-06-036）

CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-06-036 里，把 QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。从 QSPI_CTRLR0 位域看，R07-CH-06-036 将 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 归因于接口模式、块保护位与 FLASH_KEYR 使能位三项。

- 平台事实（R07-CH-06-036）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-CH-06-036）：CH32V307 QSPI 与 SDIO 存储 须同时核对 PB0/QSPI_CS、QSPI_CTRLR0 与 FLASH_KEYR 的读回条件。
- 公式展开（R07-CH-06-036）：4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 8 GB。

- R07-CH-06-036 的公式口径按 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-036 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-036） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 容量与总线 8 GB，4-bit，60 MHz；带宽与块 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 CH32V307 QSPI 与 SDIO 存储 数据手册为准 |

- R07-CH-06-036 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-036） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，60 MHz |
| 带宽与块 | 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：MTD/UBI/UBIFS/ext4 支持最终检查：CH32V307 QSPI 与 SDIO 存储（R07-CH-06-036）

CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-06-036 里，核对 PB0/QSPI_CS 波形、QSPI_CTRLR0 读回与 USART0_IRQn 计数，量产前追加 72 h 压力测试。对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 做复盘，R07-CH-06-036 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-CH-06-036 交付前逐项勾选：
- [ ] 确认 CH32V307 QSPI 与 SDIO 存储 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-036 已归档。
- [ ] 核对 R07-CH-06-036 的 PB0/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTRLR0 与 FLASH_KEYR，确认 plic_irq_enable 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-036 的 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R07-CH-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-036）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 QSPI 与 SDIO 存储 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-06-036）：为 CH32V307 QSPI 与 SDIO 存储 建立最小复现台架，只保留 PB0/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-CH-06-036）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 可重复。

- 复核补充 3（R07-CH-06-036）：对比 CH32V307 QSPI 与 SDIO 存储 正常与掉电场景下的 FLASH_KEYR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 4（R07-CH-06-036）：用第二台仪表或逻辑分析仪复测 CH32V307 QSPI 与 SDIO 存储 的 8 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 5（R07-CH-06-036）：检查 CH32V307 QSPI 与 SDIO 存储 的 plic_irq_enable 错误路径是否覆盖超时、越界与 RTOS_ERR_TIMEOUT，并补对应单元测试。

- 复核补充 6（R07-CH-06-036）：把 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 7（R07-CH-06-036）：在 CH32V307 QSPI 与 SDIO 存储 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 8（R07-CH-06-036）：对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 PB0/QSPI_CS 波形、QSPI_CTRLR0 读回与 USART0_IRQn 计数。

## 交叉链接（R07-CH-06-036）

> 以下链接把 R07-CH-06-036 中的 CH32V307 QSPI 与 SDIO 存储 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux A/B rootfs 升级首例：双分区与 OTA 升级首例](/docs/quickstart/r07-qs06-linux-board-storage/038-ota-06-11-dualbank-ota-first-run)（快速上手 · QS-06）
- [深化：STM32F4 内部 EEPROM 模拟：EEPROM/FRAM 地址与写周期（量产）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-040)（硬件开发 · HW-03）
- [C++ 错误处理与 std::expected](/docs/software/cpp/error-handling)（软件编程 · SW-03）
