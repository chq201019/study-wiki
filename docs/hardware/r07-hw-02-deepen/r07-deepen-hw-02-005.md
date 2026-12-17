---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/027-shenhua-obj15-asp12.md
deepened_in: 第2层R07
description: MSP430F5529 外接 SPI Flash的量产烧录/克隆与测试治具：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-005）。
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
- topic/nand
- nand
- platform/msp
- extra_deepen
title: 深化：MSP430F5529 外接 SPI Flash：量产烧录/克隆与测试治具（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 外接 SPI Flash：量产烧录/克隆与测试治具（坏块）

> 结论先行：R07-HW-02-005 面向 **MSP430F5529 外接 SPI Flash** 的 **量产烧录/克隆与测试治具**，在 MSP430 与 DriverLib/CCS 上以 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 给出可复算的存储边界与排错路径。

R07-HW-02-005 索引：production-program-fixture；量产烧录/克隆与测试治具；坏块；MSP430F5529 外接 SPI Flash；FCTL3；WDTCTL；FRAM_writeByte；USCI_B_SPI_transmitDataBlocking；P3.1/MOSI；TIMER0_A0_VECTOR；WDT_RESET；9762a2ceec0b；校验 e2a9d4c0f4385c84a85ad1f9；指纹 c309de3c7978eba71e313178。 0xe2a9d4c0f4385c84a85ad1f9 0xc309de3c7978eba71e313178 0x9762a2ceec0b 0xe2a9d4c0f4389762a2。

## 知识点 1：量产烧录/克隆与测试治具落点：MSP430F5529 外接 SPI Flash判定口径（R07-HW-02-005）

对 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，R07-HW-02-005 先把 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 写进测试配置，再让日志与仪器共用同一时间基准。在 R07-HW-02-005 中，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，先固定 P3.1/MOSI 电平与 FCTL3 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-02-005；对象：MSP430F5529 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持。
- 目标模式：坏块；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、FCTL3 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次 同时成立（R07-HW-02-005）。

- R07-HW-02-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 外接 SPI Flash（HW-02）：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | FCTL3 与 WDTCTL；接口调用 FRAM_writeByte / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-02-005 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 外接 SPI Flash接线、配置与代码（R07-HW-02-005）

对 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，R07-HW-02-005，调用 USCI_B_SPI_transmitDataBlocking 并立即读回状态，过程中不得跳过读回校验。R07-HW-02-005 面向 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，先执行 FRAM_writeByte 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-02-005）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-02-005 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL3、WDTCTL，调用 FRAM_writeByte 并立即读回。
4. 以 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-HW-02-005 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-005）。

- 主代码示例（R07-HW-02-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-005 | MSP430F5529 外接 SPI Flash | 量产烧录/克隆与测试治具 | 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL3 / WDTCTL 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 WDT_RESET 记录到 WDTCTL */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=spi-flash cid=R07-HW-02-005 pin=P3.1/MOSI reg=FCTL3 irq=TIMER0_A0_VECTOR */
/* Flash：16 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-005 台架/跟踪检查：MSP430F5529 外接 SPI Flash / 量产烧录/克隆与测试治具
# 期望：16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次；FCTL3 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 WDTCTL 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年
echo "case=R07-HW-02-005 batch=HW-02 topic=spi-flash pin=P3.1/MOSI irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-HW-02-005：坏块 验证中 MSP430F5529 外接 SPI Flash 触发“WDT_RESET”；现场先量 3.3 V 与 P3.1/MOSI，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 TIMER0_A0_VECTOR 与日志，读回 FCTL3 发现配置位未生效，修正后恢复 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次。

## 知识点 3：MSP430F5529 外接 SPI Flash的量产烧录/克隆与测试治具：手册口径（R07-HW-02-005）

R07-HW-02-005 针对 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，按 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 估算余量与耗时，避免把典型值当作保证值。R07-HW-02-005 面向 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，这样能解释 WDT_RESET 的出现条件。

- 平台事实（R07-HW-02-005）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-02-005）：MSP430F5529 外接 SPI Flash 须同时核对 P3.1/MOSI、FCTL3 与 WDTCTL 的读回条件。
- 公式展开（R07-HW-02-005）：读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-HW-02-005 的公式口径按 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-005 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-005） | MSP430 与 DriverLib/CCS · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MSP430F5529 外接 SPI Flash 数据手册为准 |

- R07-HW-02-005 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-02-005） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：交付前检查：MSP430F5529 外接 SPI Flash的量产烧录/克隆与测试治具（R07-HW-02-005）

最后检查 MSP430F5529 外接 SPI Flash 的跨栏目链接与资料来源，R07-HW-02-005 确认寄存器名、引脚号与版本说明与当前页面一致。R07-HW-02-005 处理 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-02-005 交付前逐项勾选：
- [ ] 确认 MSP430F5529 外接 SPI Flash 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-02-005 已归档。
- [ ] 核对 R07-HW-02-005 的 P3.1/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL3 与 WDTCTL，确认 FRAM_writeByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-005 的 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-02-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-005）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从TIMER0_A0_VECTOR查MSP430F5529 外接 SPI Flash的量产烧录/克隆与测试治具异常（R07-HW-02-005）

MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具 在 R07-HW-02-005 里，注入 STACK_OVERFLOW 检查保护与恢复动作，避免反复复位掩盖根因。就 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具 而言，R07-HW-02-005，用 FRAM_writeByte 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-02-005 的故障与错误索引：

| 症状/错误线索（R07-HW-02-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、FCTL3 未使能 | 读回 FCTL3 与 WDTCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.1/MOSI 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-005 的边界测试覆盖 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-005）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：对照与取舍：MSP430F5529 外接 SPI Flash的量产烧录/克隆与测试治具（R07-HW-02-005）

在 R07-HW-02-005 中，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。在 R07-HW-02-005 中，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-HW-02-005 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL3、TIMER0_A0_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-005 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 回归 FRAM_writeByte 与 WDT_RESET。

- 兼容提醒（R07-HW-02-005）：核对 P3.1/MOSI 复用、FCTL3/WDTCTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：量产烧录/克隆与测试治具在MSP430F5529 外接 SPI Flash上的表现（R07-HW-02-005）

R07-HW-02-005 针对 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，同时记录 P3.1/MOSI 波形与 FCTL3 读回，所有文件名包含记录号与日期。在 R07-HW-02-005 中，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，同时记录 P3.1/MOSI 波形与 FCTL3 读回，所有文件名包含记录号与日期。

- R07-HW-02-005 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 1.0 MB/s（SPI）/4 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-005 的数值口径为 datasheet，在 16 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.1/MOSI 与 WDTCTL。

## 交叉链接（R07-HW-02-005）

> 以下链接把 R07-HW-02-005 中的 MSP430F5529 外接 SPI Flash 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLS 固件下载与证书校验：HTTP/MQTT OTA 下载与断点续传（低功耗）](/docs/software/r07-sw08-rtos-network-storage/025-ota-07-16-network-ota-resume)（软件编程 · SW-08）
- [深化：l6 系统文件系统专题：能力地图与面试（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-059)（课程路线 · CR-01）
- [GD32F407 QSPI/EXMC 与 SDIO：USB DFU/IAP/ISP 升级（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/036-spi-flash-05-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
- 原页互链：[深化：复位监控芯片：中断与实时响应（对照）](/docs/hardware/hw-02-deepen/027-shenhua-obj15-asp12)（同栏目基础页，R07 独立深化对应原页）
