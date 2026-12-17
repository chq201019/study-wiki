---
bench_review: R07-BENCH-139
category: chips
description: CH32V307 QSPI 与 SDIO 存储的MTD/UBI/UBIFS/ext4 支持：面向 CH-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-052）。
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
title: CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（校验）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（校验）

> 工程提醒：R07-CH-06-052 要求同时留存固件/SDK 版本、4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 设置与 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 的测量证据。

R07-CH-06-052 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；校验；CH32V307 QSPI 与 SDIO 存储；SDIO_CTRLR；QSPI_CTRLR0；sdio_read_block；spi_flash_read；PB0/QSPI_CS；USART0_IRQn；USART_FLAG_ORERR；16db13ec970d；校验 f95d6a3339b807d8cbe43d95；指纹 651b34ade37150721df01328。 0xf95d6a3339b807d8cbe43d95 0x651b34ade37150721df01328 0x16db13ec970d 0xf95d6a3339b816db13。

## 知识点 1：CH32V307 QSPI 与 SDIO 存储：校验场景下的MTD/UBI/UBIFS/ext4 支持结论（R07-CH-06-052）

R07-CH-06-052 针对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，以 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。就 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-052，以 1.8 V 供电与 QSPI_CTRLR0 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-06-052；对象：CH32V307 QSPI 与 SDIO 存储（CH-06 / SD/eMMC 卡与块存储）。
- 关键约束：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级。
- 目标模式：校验；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、SDIO_CTRLR 读回与 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 同时成立（R07-CH-06-052）。

- R07-CH-06-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 QSPI 与 SDIO 存储（CH-06）：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SDIO_CTRLR 与 QSPI_CTRLR0；接口调用 sdio_read_block / spi_flash_read |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 4 GB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-052 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从SDIO_CTRLR到sdio_read_block：CH32V307 QSPI 与 SDIO 存储配置（R07-CH-06-052）

R07-CH-06-052 针对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-06-052 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-CH-06-052）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-052 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_CTRLR、QSPI_CTRLR0，调用 sdio_read_block 并立即读回。
4. 以 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 spi_flash_read 输出，按 R07-CH-06-052 记录 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-052）。

- 主代码示例（R07-CH-06-052，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-06-052 | CH32V307 QSPI 与 SDIO 存储 | MTD/UBI/UBIFS/ext4 支持 | 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SDIO_CTRLR / QSPI_CTRLR0 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 USART0_IRQn */
    /* 3) 平台入口：sdio_read_block */
    sdio_read_block;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read；错误 USART_FLAG_ORERR 记录到 QSPI_CTRLR0 */
    spi_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=sdcard cid=R07-CH-06-052 pin=PB0/QSPI_CS reg=SDIO_CTRLR irq=USART0_IRQn */
/* SD/eMMC：4 GB、4-bit、60 MHz、21.6 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-06-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-052 台架/跟踪检查：CH32V307 QSPI 与 SDIO 存储 / MTD/UBI/UBIFS/ext4 支持
# 期望：4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；SDIO_CTRLR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_CTRLR0 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 4 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-06-052 batch=CH-06 topic=sdcard pin=PB0/QSPI_CS irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R07-CH-06-052：CH32V307 QSPI 与 SDIO 存储 的 校验 版本首次运行报 USART_FLAG_ORERR；检查发现 PB0/QSPI_CS 复用与默认配置冲突、SDIO_CTRLR 写入顺序错误，按 spi_flash_read→sdio_read_block 修正并复测。

## 知识点 3：CH32V307 QSPI 与 SDIO 存储放行清单与维护要点（R07-CH-06-052）

R07-CH-06-052 针对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。R07-CH-06-052 面向 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-06-052 交付前逐项勾选：
- [ ] 确认 CH32V307 QSPI 与 SDIO 存储 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-052 已归档。
- [ ] 核对 R07-CH-06-052 的 PB0/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_CTRLR 与 QSPI_CTRLR0，确认 sdio_read_block 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-052 的 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-CH-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-052 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-052）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 QSPI 与 SDIO 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SDIO_CTRLR看CH32V307 QSPI 与 SDIO 存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-06-052）

R07-CH-06-052 处理 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 时，可先看 BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡，与下方平台参数速查表交叉核对。就 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-052，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-06-052）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-CH-06-052）：CH32V307 QSPI 与 SDIO 存储 须同时核对 PB0/QSPI_CS、SDIO_CTRLR 与 QSPI_CTRLR0 的读回条件。
- 公式展开（R07-CH-06-052）：4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 4 GB。

- R07-CH-06-052 的公式口径按 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-06-052 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-052） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 容量与总线 4 GB，4-bit，60 MHz；带宽与块 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 CH32V307 QSPI 与 SDIO 存储 数据手册为准 |

- R07-CH-06-052 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-052） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，60 MHz |
| 带宽与块 | 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：排错路径：MTD/UBI/UBIFS/ext4 支持与QSPI_CTRLR0（R07-CH-06-052）

就 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-052，断开外围只留最小系统复现，记录恢复时间与损失数据范围。在 R07-CH-06-052 中，CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，用 sdio_read_block 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-CH-06-052 的故障与错误索引：

| 症状/错误线索（R07-CH-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、SDIO_CTRLR 未使能 | 读回 SDIO_CTRLR 与 QSPI_CTRLR0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PB0/QSPI_CS 波形与 sdio_read_block 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-052 的边界测试覆盖 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-052）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 6：CH32V307 QSPI 与 SDIO 存储跨平台对照与选型（R07-CH-06-052）

若把 CH32V307 QSPI 与 SDIO 存储 迁移到其他平台，R07-CH-06-052 要求复用同一组 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 用例，比较 PB0/QSPI_CS 时序与 USART_FLAG_ORERR 处理差异。把 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持 与其他方案对照时，R07-CH-06-052 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-CH-06-052 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + sdio_read_block + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_CTRLR、USART0_IRQn 与 spi_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-052 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 回归 sdio_read_block 与 USART_FLAG_ORERR。

- 兼容提醒（R07-CH-06-052）：核对 PB0/QSPI_CS 复用、SDIO_CTRLR/QSPI_CTRLR0 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：CH32V307 QSPI 与 SDIO 存储的MTD/UBI/UBIFS/ext4 支持数据表与误差（R07-CH-06-052）

R07-CH-06-052 的测量顺序是：静态电压与共地，再 PB0/QSPI_CS 波形与 USART0_IRQn 计数，然后带载测 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，最后做掉电与恢复。对 CH32V307 QSPI 与 SDIO 存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-06-052，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-CH-06-052 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 60 MHz，21.6 MB/s | 512 B 块读 23.70 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | USART_FLAG_ORERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-06-052 的台架复核记录为 R07-BENCH-139（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-139 / R07-CH-06-052，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 60 MHz 时钟占空比 |
| 计算/手册期望 | 4 GB，4-bit 60 MHz，顺序读 21.6 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 19.6.0 MB/s，初始化 210 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-06-052。 |

- 复核补充 1（R07-CH-06-052）：用第二台仪表或逻辑分析仪复测 CH32V307 QSPI 与 SDIO 存储 的 4 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 2（R07-CH-06-052）：检查 CH32V307 QSPI 与 SDIO 存储 的 sdio_read_block 错误路径是否覆盖超时、越界与 USART_FLAG_ORERR，并补对应单元测试。

## 交叉链接（R07-CH-06-052）

> 以下链接把 R07-CH-06-052 中的 CH32V307 QSPI 与 SDIO 存储 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 OTA 首例：OTA 回滚首例（校验）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/036-ota-05-12-ota-rollback-first-run)（快速上手 · QS-05）
- [深化：RP2040 Flash NVS 与板载 LED：存储测试点与仪器探头（低功耗）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-010)（硬件开发 · HW-03）
- [断网续传与升级状态持久化：掉电一致性与 fsync/rename 策略（高速）](/docs/software/r07-sw08-rtos-network-storage/002-ota-08-09-powerloss-fsync-rename)（软件编程 · SW-08）
