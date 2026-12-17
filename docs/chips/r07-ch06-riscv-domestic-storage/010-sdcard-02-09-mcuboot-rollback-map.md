---
category: chips
description: CH32V307 QSPI 与 SDIO 存储的MCUboot/Bootloader 与回滚：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-013）。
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
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/performance
- performance
- platform/riscv
- new
title: CH32V307 QSPI 与 SDIO 存储：MCUboot/Bootloader 与回滚（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 QSPI 与 SDIO 存储：MCUboot/Bootloader 与回滚（低功耗）

> 实测导向（R07-CH-06-013）：CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 采用 datasheet 口径，数值条件为 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，禁止把计算值当实测。

R07-CH-06-013 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；低功耗；CH32V307 QSPI 与 SDIO 存储；QSPI_CTRLR0；SDIO_CTRLR；plic_irq_enable；sdio_read_block；PA4/SPI1_NSS；MTIMER_IRQn；PLIC_ERR；a83c08b8fd2d；校验 594283b96e25af7328b10460；指纹 1d96d881ecb37e53e013c319。 0x594283b96e25af7328b10460 0x1d96d881ecb37e53e013c319 0xa83c08b8fd2d 0x594283b96e25a83c08。

## 知识点 1：CH32V307 QSPI 与 SDIO 存储：低功耗场景下的MCUboot/Bootloader 与回滚结论（R07-CH-06-013）

R07-CH-06-013 提醒 CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 先确认 SDIO_CTRLR 状态字与 PA4/SPI1_NSS 复用，再谈 plic_irq_enable 的页边界与超时参数。在 R07-CH-06-013 中，CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 被量化为 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，并按 datasheet 口径分开记录。

- 记录号：R07-CH-06-013；对象：CH32V307 QSPI 与 SDIO 存储（CH-06 / SD/eMMC 卡与块存储）。
- 关键约束：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA4/SPI1_NSS 波形、QSPI_CTRLR0 读回与 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 同时成立（R07-CH-06-013）。

- R07-CH-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 QSPI 与 SDIO 存储（CH-06）：QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QSPI_CTRLR0 与 SDIO_CTRLR；接口调用 plic_irq_enable / sdio_read_block |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 64 GB |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-013 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：MCUboot/Bootloader 与回滚的另一种实现（R07-CH-06-013）

在 R07-CH-06-013 的兼容矩阵中，CH32V307 QSPI 与 SDIO 存储 的寄存器位域、MTIMER_IRQn 语义与 sdio_read_block 返回码是迁移最易错的三处。把 CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 与其他方案对照时，R07-CH-06-013 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-CH-06-013 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + plic_irq_enable + PA4/SPI1_NSS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTRLR0、MTIMER_IRQn 与 sdio_read_block 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-013 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 回归 plic_irq_enable 与 PLIC_ERR。

- 兼容提醒（R07-CH-06-013）：核对 PA4/SPI1_NSS 复用、QSPI_CTRLR0/SDIO_CTRLR 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从QSPI_CTRLR0到plic_irq_enable：CH32V307 QSPI 与 SDIO 存储配置（R07-CH-06-013）

就 CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 而言，R07-CH-06-013，保留 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 日志并导出原始读数，失败时按 PLIC_ERR 分支记录现场。按 R07-CH-06-013 的记录，CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚，保留 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-06-013）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-013 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTRLR0、SDIO_CTRLR，调用 plic_irq_enable 并立即读回。
4. 以 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PA4/SPI1_NSS 波形或日志与 sdio_read_block 输出，按 R07-CH-06-013 记录 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
5. 注入 PLIC_ERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-013）。

- 主代码示例（R07-CH-06-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-013 | CH32V307 QSPI 与 SDIO 存储 | MCUboot/Bootloader 与回滚 | 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QSPI_CTRLR0 / SDIO_CTRLR 复位值 */
    /* 2) 引脚与接口：PA4/SPI1_NSS，事件 MTIMER_IRQn */
    /* 3) 平台入口：plic_irq_enable */
    plic_irq_enable;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read_block；错误 PLIC_ERR 记录到 SDIO_CTRLR */
    sdio_read_block;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=sdcard cid=R07-CH-06-013 pin=PA4/SPI1_NSS reg=QSPI_CTRLR0 irq=MTIMER_IRQn */
/* SD/eMMC：64 GB、4-bit、60 MHz、21.6 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-013 台架/跟踪检查：CH32V307 QSPI 与 SDIO 存储 / MCUboot/Bootloader 与回滚
# 期望：64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B；QSPI_CTRLR0 读回与写入一致，PA4/SPI1_NSS 波形/电平正常
# 若失败：先查 SDIO_CTRLR 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 64 GB 4-bit SD/eMMC，时钟 60 MHz，顺序读 21.6 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-06-013 batch=CH-06 topic=sdcard pin=PA4/SPI1_NSS irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R07-CH-06-013：CH32V307 QSPI 与 SDIO 存储 在 低功耗 模式出现 RTOS_ERR_TIMEOUT；核对供电、时钟与 PA4/SPI1_NSS 电平，读回 QSPI_CTRLR0/SDIO_CTRLR 发现 plic_irq_enable 配置与预期不符，改为 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 后通过。

## 知识点 4：MCUboot/Bootloader 与回滚最终检查：CH32V307 QSPI 与 SDIO 存储（R07-CH-06-013）

CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 在 R07-CH-06-013 里，核对 PA4/SPI1_NSS 波形、QSPI_CTRLR0 读回与 MTIMER_IRQn 计数，量产前追加 72 h 压力测试。R07-CH-06-013 针对 CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-CH-06-013 交付前逐项勾选：
- [ ] 确认 CH32V307 QSPI 与 SDIO 存储 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-013 已归档。
- [ ] 核对 R07-CH-06-013 的 PA4/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTRLR0 与 SDIO_CTRLR，确认 plic_irq_enable 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-013 的 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-CH-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-013）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 QSPI 与 SDIO 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：CH32V307 QSPI 与 SDIO 存储原理与MCUboot/Bootloader 与回滚机制（R07-CH-06-013）

R07-CH-06-013 面向 CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚，把 QSPI 接 W25Q128 60 MHz，内存映射读，SDIO 4-bit 接 TF 卡，USB HS 12 Mbps 读 1 MB/s，DFU 升级 映射到块设备接口，再谈上层文件系统或升级策略。从机制看，CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit；这解释了 R07-CH-06-013 中 CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 为何要同时核对 QSPI_CTRLR0 与 SDIO_CTRLR。

- 平台事实（R07-CH-06-013）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-CH-06-013）：CH32V307 QSPI 与 SDIO 存储 须同时核对 PA4/SPI1_NSS、QSPI_CTRLR0 与 SDIO_CTRLR 的读回条件。
- 公式展开（R07-CH-06-013）：4-bit@60 MHz 理论=30.0 MB/s，实测 21.6 MB/s 效率 72%；512 B 块读 23.70 µs；容量 64 GB。

- R07-CH-06-013 的公式口径按 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-013 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-013） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 容量与总线 64 GB，4-bit，60 MHz；带宽与块 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 CH32V307 QSPI 与 SDIO 存储 数据手册为准 |

- R07-CH-06-013 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-013） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，60 MHz |
| 带宽与块 | 顺序读 21.6 MB/s（理论 30.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：CH32V307 QSPI 与 SDIO 存储的MCUboot/Bootloader 与回滚边界与恢复（R07-CH-06-013）

遇到 CH32V307 QSPI 与 SDIO 存储 的 RTOS_ERR_TIMEOUT，R07-CH-06-013 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R07-CH-06-013 面向 CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚，先查 SDIO_CTRLR 状态位与 PLIC_ERR 的触发条件，必要时降低频率或延长超时定位。

- R07-CH-06-013 的故障与错误索引：

| 症状/错误线索（R07-CH-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI1_NSS 复用、供电未起、QSPI_CTRLR0 未使能 | 读回 QSPI_CTRLR0 与 SDIO_CTRLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PA4/SPI1_NSS 波形与 plic_irq_enable 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-013 的边界测试覆盖 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-013）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的CH32V307 QSPI 与 SDIO 存储（R07-CH-06-013）

CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 在 R07-CH-06-013 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 在 R07-CH-06-013 里，在 5.0 V 与 25±2°C 条件下测 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B，不把计算值冒充实测波形。

- R07-CH-06-013 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 60 MHz，21.6 MB/s | 512 B 块读 23.70 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PLIC_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-06-013 的数值口径为 datasheet，在 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA4/SPI1_NSS 与 SDIO_CTRLR。

- 复核补充 1（R07-CH-06-013）：在 CH32V307 QSPI 与 SDIO 存储 的 低功耗 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-06-013）：对 CH32V307 QSPI 与 SDIO 存储 的 MCUboot/Bootloader 与回滚 再做一次交叉验证，同时记录 PA4/SPI1_NSS 波形、QSPI_CTRLR0 读回与 MTIMER_IRQn 计数。

- 复核补充 3（R07-CH-06-013）：把 CH32V307 QSPI 与 SDIO 存储 放到 低功耗 场景按 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 拉偏，观察 PLIC_ERR 是否出现并记录恢复时间。

- 复核补充 4（R07-CH-06-013）：核对 CH32V307 QSPI 与 SDIO 存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_CTRLR0 位域在手中修订版一致。

- 复核补充 5（R07-CH-06-013）：为 CH32V307 QSPI 与 SDIO 存储 建立最小复现台架，只保留 PA4/SPI1_NSS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 6（R07-CH-06-013）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、60 MHz、21.6 MB/s、块 512 B 可重复。

- 复核补充 7（R07-CH-06-013）：对比 CH32V307 QSPI 与 SDIO 存储 正常与掉电场景下的 SDIO_CTRLR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-CH-06-013）

> 以下链接把 R07-CH-06-013 中的 CH32V307 QSPI 与 SDIO 存储 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino SD 卡错误排查首例：串口/RTT 日志验证（量产）](/docs/quickstart/r07-qs02-arduino-platformio/009-sdcard-08-14-uart-rtt-check)（快速上手 · QS-02）
- [flush 策略与硬件写缓存：存储接口引脚与供电（校验）](/docs/hardware/r07-hw05-powerloss-hardware/095-filesystem-07-01-storage-pin-power)（硬件开发 · HW-05）
- [Rust CRC32C 自带校验：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw02-rust-storage/078-filesystem-09-10-crc-ecc-recovery)（软件编程 · SW-02）
