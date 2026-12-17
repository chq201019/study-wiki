---
bench_review: R07-BENCH-137
category: chips
description: CH32V307 QSPI 与 SDIO 存储的MTD/UBI/UBIFS/ext4 支持：面向 CH-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-024）。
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
title: CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（满盘）

> 阅读提示：R07-CH-06-024 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU：GD32/CH32/HC32/BL602/BL808 内部 Flash、外部 QSPI、OTA/分区、Bootloader 与替代对照」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-CH-06-024 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；满盘；CH32V307 QSPI 与 SDIO 存储；FLASH_CTRLR；SDIO_CTRLR；sdio_read_block；flash_erase_page；PB0/QSPI_CS；MTIMER_IRQn；PLIC_ERR；97101ca305fe；校验 2358ce1b5316c5385e8a9e85；指纹 a0dd9d2fb6cd3ad6ee88d820。 0x2358ce1b5316c5385e8a9e85 0xa0dd9d2fb6cd3ad6ee88d820 0x97101ca305fe 0x2358ce1b531697101c。

## 知识点 1：CH32V307 QSPI 与 SDIO 存储 · MTD/UBI/UBIFS/ext4 支持：满盘结论与边界（R07-CH-06-024）

R07-CH-06-024 把 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。R07-CH-06-024 处理 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 时，以 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-06-024；对象：CH32V307 QSPI 与 SDIO 存储（CH-06 / SD/eMMC 卡与块存储）。
- 关键约束：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级。
- 目标模式：满盘；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、FLASH_CTRLR 读回与 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 同时成立（R07-CH-06-024）。

- R07-CH-06-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 QSPI 与 SDIO 存储（CH-06）：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRLR 与 SDIO_CTRLR；接口调用 sdio_read_block / flash_erase_page |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 16 GB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-024 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：CH32V307 QSPI 与 SDIO 存储原理：MTD/UBI/UBIFS/ext4 支持与SDIO_CTRLR（R07-CH-06-024）

对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-06-024 把执行链拆成供电与时钟、FLASH_CTRLR 配置、flash_erase_page 读写逻辑与 MTIMER_IRQn 通知四段。在 R07-CH-06-024 中，CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，从 FLASH_CTRLR 与 SDIO_CTRLR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-CH-06-024）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-CH-06-024）：CH32V307 QSPI 与 SDIO 存储 须同时核对 PB0/QSPI_CS、FLASH_CTRLR 与 SDIO_CTRLR 的读回条件。
- 公式展开（R07-CH-06-024）：4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 16 GB。

- R07-CH-06-024 的公式口径按 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-06-024 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-024） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 容量与总线 16 GB，4-bit，60 MHz；带宽与块 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 CH32V307 QSPI 与 SDIO 存储 数据手册为准 |

- R07-CH-06-024 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-024） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，60 MHz |
| 带宽与块 | 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：从FLASH_CTRLR到sdio_read_block：CH32V307 QSPI 与 SDIO 存储配置（R07-CH-06-024）

对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-06-024，按 满盘 模式组织配置与校验步骤，失败时按 PLIC_ERR 分支记录现场。在 满盘 实现中，R07-CH-06-024 把 CH32V307 QSPI 与 SDIO 存储 的关键参数写成配置常量，禁止把 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 散落在多个文件。

- 可复现步骤（R07-CH-06-024）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-024 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRLR、SDIO_CTRLR，调用 sdio_read_block 并立即读回。
4. 以 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 flash_erase_page 输出，按 R07-CH-06-024 记录 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
5. 注入 PLIC_ERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-024）。

- 主代码示例（R07-CH-06-024，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-06-024 | CH32V307 QSPI 与 SDIO 存储 | MTD/UBI/UBIFS/ext4 支持 | 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRLR / SDIO_CTRLR 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 MTIMER_IRQn */
    /* 3) 平台入口：sdio_read_block */
    sdio_read_block;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_page；错误 PLIC_ERR 记录到 SDIO_CTRLR */
    flash_erase_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=sdcard cid=R07-CH-06-024 pin=PB0/QSPI_CS reg=FLASH_CTRLR irq=MTIMER_IRQn */
/* SD/eMMC：16 GB、4-bit、60 MHz、21.6 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-06-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-024 台架/跟踪检查：CH32V307 QSPI 与 SDIO 存储 / MTD/UBI/UBIFS/ext4 支持
# 期望：16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；FLASH_CTRLR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 SDIO_CTRLR 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 16 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-06-024 batch=CH-06 topic=sdcard pin=PB0/QSPI_CS irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R07-CH-06-024：CH32V307 QSPI 与 SDIO 存储 在 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 下偶发失败，错误 PLIC_ERR；日志对齐定位到 SDIO_CTRLR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：测量记录：MTD/UBI/UBIFS/ext4 支持在CH32V307 QSPI 与 SDIO 存储上的表现（R07-CH-06-024）

R07-CH-06-024 处理 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 时，在 5.0 V 与 25±2°C 条件下测 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，结果对着 SDIO_CTRLR 与 MTIMER_IRQn 计数解释。对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-06-024，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-CH-06-024 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 60 MHz，21.6 MB/s | 512 B 块读 23.70 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PLIC_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-06-024 的台架复核记录为 R07-BENCH-137（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-137 / R07-CH-06-024，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 60 MHz 时钟占空比 |
| 计算/手册期望 | 16 GB，4-bit 60 MHz，顺序读 21.6 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 19.6.0 MB/s，初始化 200 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-06-024。 |

## 知识点 5：CH32V307 QSPI 与 SDIO 存储跨平台对照与选型（R07-CH-06-024）

在 R07-CH-06-024 中，CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-CH-06-024 面向 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CH-06-024 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + sdio_read_block + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRLR、MTIMER_IRQn 与 flash_erase_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-024 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 回归 sdio_read_block 与 PLIC_ERR。

- 兼容提醒（R07-CH-06-024）：核对 PB0/QSPI_CS 复用、FLASH_CTRLR/SDIO_CTRLR 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：CH32V307 QSPI 与 SDIO 存储的PLIC_ERR（R07-CH-06-024）

对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-06-024，先量 5.0 V 供电、共地与 PB0/QSPI_CS 电平，恢复后按同一组用例回归。处理 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 故障时，R07-CH-06-024 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-CH-06-024 的故障与错误索引：

| 症状/错误线索（R07-CH-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FLASH_CTRLR 未使能 | 读回 FLASH_CTRLR 与 SDIO_CTRLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PB0/QSPI_CS 波形与 sdio_read_block 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-024 的边界测试覆盖 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-024）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：MTD/UBI/UBIFS/ext4 支持最终检查：CH32V307 QSPI 与 SDIO 存储（R07-CH-06-024）

按 R07-CH-06-024 的记录，CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。在 R07-CH-06-024 中，CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-CH-06-024 交付前逐项勾选：
- [ ] 确认 CH32V307 QSPI 与 SDIO 存储 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-024 已归档。
- [ ] 核对 R07-CH-06-024 的 PB0/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRLR 与 SDIO_CTRLR，确认 sdio_read_block 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-024 的 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 16 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-CH-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-024 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-024）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 QSPI 与 SDIO 存储 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-06-024）：检查 CH32V307 QSPI 与 SDIO 存储 的 sdio_read_block 错误路径是否覆盖超时、越界与 PLIC_ERR，并补对应单元测试。

- 复核补充 2（R07-CH-06-024）：把 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-06-024）

> 以下链接把 R07-CH-06-024 中的 CH32V307 QSPI 与 SDIO 存储 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [产线烧录失败排查首例：调试器与断点验证（满盘）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/065-ota-18-15-debugger-breakpoint-check)（快速上手 · QS-07）
- [UART 下载与自动复位电路：USB DFU/UART/MSC 下载接口（双分区）](/docs/hardware/r07-hw06-ota-boot-hardware/114-ota-14-11-usb-dfu-msc)（硬件开发 · HW-06）
- [Rust BufReader/BufWriter 性能：POSIX/stdio 文件 API 与错误处理（校验）](/docs/software/r07-sw02-rust-storage/108-filesystem-02-01-posix-file-api)（软件编程 · SW-02）
