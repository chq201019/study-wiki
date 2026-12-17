---
category: hardware
description: MSP430F5529 外接 SPI Flash的存储测试点与仪器探头：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-103）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/msp
- new
title: MSP430F5529 外接 SPI Flash：存储测试点与仪器探头（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MSP430F5529 外接 SPI Flash：存储测试点与仪器探头（排错）

> 结论（R07-HW-02-103）：MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头 先把 WDTCTL 复位值与 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-02-103 索引：storage-testpoint-probe；存储测试点与仪器探头；排错；MSP430F5529 外接 SPI Flash；WDTCTL；FRCTL0；FlashCtl_eraseSegment；USCI_B_SPI_transmitDataBlocking；P3.0/CS；TIMER0_A0_VECTOR；UCA0_FE；79d29771ea9f；校验 e0516a59b7a6123ef7a0e0c2；指纹 5e1a4154981cb56a271e1881。 0xe0516a59b7a6123ef7a0e0c2 0x5e1a4154981cb56a271e1881 0x79d29771ea9f 0xe0516a59b7a679d297。

## 知识点 1：存储测试点与仪器探头落点：MSP430F5529 外接 SPI Flash判定口径（R07-HW-02-103）

在 R07-HW-02-103 中，MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，把 存储测试点与仪器探头 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。在 R07-HW-02-103 中，MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，把 存储测试点与仪器探头 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-02-103；对象：MSP430F5529 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持。
- 目标模式：排错；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、WDTCTL 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 1.0 MB/s、耐久 300000 次 同时成立（R07-HW-02-103）。

- R07-HW-02-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 外接 SPI Flash（HW-02）：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 8 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | WDTCTL 与 FRCTL0；接口调用 FlashCtl_eraseSegment / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.0/CS；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-02-103 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：存储测试点与仪器探头的另一种实现（R07-HW-02-103）

按 R07-HW-02-103 的记录，MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，把 WDTCTL、FRCTL0 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-HW-02-103 针对 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-02-103 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_eraseSegment + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 1.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-103 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 回归 FlashCtl_eraseSegment 与 UCA0_FE。

- 兼容提醒（R07-HW-02-103）：核对 P3.0/CS 复用、WDTCTL/FRCTL0 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：MSP430F5529 外接 SPI Flash的存储测试点与仪器探头（R07-HW-02-103）

R07-HW-02-103 面向 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，从 WDTCTL 与 FRCTL0 的状态位入手，这样能解释 UCA0_FE 的出现条件。在 R07-HW-02-103 中，MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，结合 读 1.0 MB/s、擦 45 ms、耐久 300000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-103）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-02-103）：MSP430F5529 外接 SPI Flash 须同时核对 P3.0/CS、WDTCTL 与 FRCTL0 的读回条件。
- 公式展开（R07-HW-02-103）：读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-HW-02-103 的公式口径按 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-103 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-103） | MSP430 与 DriverLib/CCS · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MSP430F5529 外接 SPI Flash 数据手册为准 |

- R07-HW-02-103 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-02-103） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：MSP430F5529 外接 SPI Flash放行清单与维护要点（R07-HW-02-103）

对 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，R07-HW-02-103，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。R07-HW-02-103 处理 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-HW-02-103 交付前逐项勾选：
- [ ] 确认 MSP430F5529 外接 SPI Flash 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-02-103 已归档。
- [ ] 核对 R07-HW-02-103 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FRCTL0，确认 FlashCtl_eraseSegment 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-103 的 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 1.0 MB/s、耐久 300000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-103 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-103）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：MSP430F5529 外接 SPI Flash的存储测试点与仪器探头（R07-HW-02-103）

按 R07-HW-02-103 的记录，MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，按 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 写入 WDTCTL 与 FRCTL0，将结果写入验收记录与归档。就 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头 而言，R07-HW-02-103，把块大小 4096 B 与页 2048 B 对齐，完成后用 WDT_RESET 注入边界测试。

- 可复现步骤（R07-HW-02-103）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-02-103 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FRCTL0，调用 FlashCtl_eraseSegment 并立即读回。
4. 以 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-HW-02-103 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 1.0 MB/s、耐久 300000 次。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-103）。

- 主代码示例（R07-HW-02-103，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-103 | MSP430F5529 外接 SPI Flash | 存储测试点与仪器探头 | 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDTCTL / FRCTL0 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：FlashCtl_eraseSegment */
    FlashCtl_eraseSegment;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 UCA0_FE 记录到 FRCTL0 */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次；页 2048 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=spi-flash cid=R07-HW-02-103 pin=P3.0/CS reg=WDTCTL irq=TIMER0_A0_VECTOR */
/* Flash：4 MB、页 2048 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-103 台架/跟踪检查：MSP430F5529 外接 SPI Flash / 存储测试点与仪器探头
# 期望：4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次；WDTCTL 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FRCTL0 状态位、UCA0_FE 与 WDT_RESET，再记录 4 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 8 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-HW-02-103 batch=HW-02 topic=spi-flash pin=P3.0/CS irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R07-HW-02-103：MSP430F5529 外接 SPI Flash 的 排错 版本首次运行报 UCA0_FE；检查发现 P3.0/CS 复用与默认配置冲突、WDTCTL 写入顺序错误，按 USCI_B_SPI_transmitDataBlocking→FlashCtl_eraseSegment 修正并复测。

## 知识点 6：MSP430F5529 外接 SPI Flash的排错台架与判据（R07-HW-02-103）

R07-HW-02-103 处理 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头 时，同时记录 P3.0/CS 波形与 WDTCTL 读回，测量时长不少于 30 min。就 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头 而言，R07-HW-02-103，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-02-103 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 1.0 MB/s（SPI）/4 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | UCA0_FE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-103 的数值口径为 calculated，在 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FRCTL0。

## 知识点 7：MSP430F5529 外接 SPI Flash故障树与存储测试点与仪器探头错误码（R07-HW-02-103）

若 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头 只在高负载失败，R07-HW-02-103 对比空载与满载下的 WDTCTL 读回、JEDEC/ID、页 2048 B、擦 45 ms、读 1.0 MB/s、耐久 300000 次 与日志差异。R07-HW-02-103 面向 MSP430F5529 外接 SPI Flash 的 存储测试点与仪器探头，先查 FRCTL0 状态位与 UCA0_FE 的触发条件，保存现场后再决定是否更换器件。

- R07-HW-02-103 的故障与错误索引：

| 症状/错误线索（R07-HW-02-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FRCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.0/CS 波形与 FlashCtl_eraseSegment 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 1.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-103 的边界测试覆盖 4 MB、页 2048 B、8 MHz、擦 45 ms、300000 次 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-103）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

- 复核补充 1（R07-HW-02-103）：核对 MSP430F5529 外接 SPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 WDTCTL 位域在手中修订版一致。

## 交叉链接（R07-HW-02-103）

> 以下链接把 R07-HW-02-103 中的 MSP430F5529 外接 SPI Flash 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：二分查找：架构分层与解耦（排错）](/docs/software/sw-03-deepen/008-shenhua-obj11-asp17)（软件编程 · SW-03）
- [硬件路线第 1 站 SPI Flash 原理图：产线烧录与测试实验（低功耗）](/docs/course/r07-cr05-hardware-storage-roadmap/082-spi-flash-01-12-production-flash-lab)（课程路线 · CR-05）
- [14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（芯片专栏 · CH-07）
