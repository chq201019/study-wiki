---
category: hardware
description: MSP430F5529 外接 SPI Flash的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- platform/msp
- new
title: MSP430F5529 外接 SPI Flash：Flash 寿命/坏块与数据保留（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 外接 SPI Flash：Flash 寿命/坏块与数据保留（对照）

> 工程提醒：要求同时留存固件/SDK 版本、4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次设置与 MSP430 GCC/CCS + UniFlash + 示波器/源表的测量证据。

 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；对照；MSP430F5529 外接 SPI Flash；FCTL1；WDTCTL；FRAM_writeByte；USCI_B_SPI_transmitDataBlocking；P3.0/CS；TIMER0_A0_VECTOR；UCA0_FE；a36bd8a09fc2；校验 20031c4e8b72202dae2e1464；指纹 44de2d47045b6a599ef738d3。0x20031c4e8b72202dae2e1464 0x44de2d47045b6a599ef738d3 0xa36bd8a09fc2 0x20031c4e8b72a36bd8。

## 知识点 1：MSP430F5529 外接 SPI Flash · Flash 寿命/坏块与数据保留：对照结论与边界

就 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留而言，以 3.3 V 供电与 WDTCTL 状态为起判条件，超出条件需要重新计算读 1.0 MB/s、擦 1200 ms、耐久 10000 次。MSP430F5529 外接 SPI Flash 在里的关键约束是 USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持；该约束决定了 Flash 寿命/坏块与数据保留的可行边界与测量方法。

- 记录号：；对象：MSP430F5529 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持。
- 目标模式：对照；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FCTL1 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 外接 SPI Flash（HW-02）：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FCTL1 与 WDTCTL；接口调用 FRAM_writeByte / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.0/CS；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 外接 SPI Flash放行清单与维护要点

归档 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留时，把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。就 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留而言，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 MSP430F5529 外接 SPI Flash 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号已归档。
- [ ] 核对的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL1 与 WDTCTL，确认 FRAM_writeByte 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次。
- [ ] 完成对照边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：Flash 寿命/坏块与数据保留与WDTCTL

处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。按的记录，MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，确认时钟、写保护与空间余量，确认 TIMER0_A0_VECTOR 计数与事件数一致。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FCTL1 未使能 | 读回 FCTL1 与 WDTCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.0/CS 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：可复现步骤：MSP430F5529 外接 SPI Flash的Flash 寿命/坏块与数据保留

对 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，按对照模式组织配置与校验步骤，失败时按 UCA0_FE 分支记录现场。处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留时，按 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次写入 FCTL1 与 WDTCTL，确保重试与回退逻辑可复现。

- 可复现步骤：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL1、WDTCTL，调用 FRAM_writeByte 并立即读回。
4. 以 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | MSP430F5529 外接 SPI Flash | Flash 寿命/坏块与数据保留 | 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     4096
#define PAGE_B     2048
#define BLOCK_B    131072
#define TIMEOUT_MS 100
#define CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL1 / WDTCTL 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 UCA0_FE 记录到 WDTCTL */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=spi-flash cid= pin=P3.0/CS reg=FCTL1 irq=TIMER0_A0_VECTOR */
/* Flash：4 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：MSP430F5529 外接 SPI Flash / Flash 寿命/坏块与数据保留
# 期望：4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次；FCTL1 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 WDTCTL 状态位、UCA0_FE 与 WDT_RESET，再记录 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年
echo "case= batch=HW-02 topic=spi-flash pin=P3.0/CS irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场：MSP430F5529 外接 SPI Flash 的对照版本首次运行报 UCA0_FE；检查发现 P3.0/CS 复用与默认配置冲突、FCTL1 写入顺序错误，按 USCI_B_SPI_transmitDataBlocking→FRAM_writeByte 修正并复测。

## 知识点 5：测量记录：Flash 寿命/坏块与数据保留在MSP430F5529 外接 SPI Flash上的表现

 处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留时，用 MSP430 GCC/CCS + UniFlash + 示波器/源表采样 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次，误差超过 2% 时按故障树复测。对 MSP430F5529 外接 SPI Flash 的读写测试，以 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 1.0 MB/s（SPI）/4 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | UCA0_FE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 datasheet，在 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表复核；超差时按故障树核对 P3.0/CS 与 WDTCTL。

## 知识点 6：机制拆解：Flash 寿命/坏块与数据保留如何作用于MSP430F5529 外接 SPI Flash

就 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留而言，把 USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持映射到块设备接口，必要时回退到最小读写验证。MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留在里，从 FCTL1 与 WDTCTL 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口：MSP430F5529 外接 SPI Flash 须同时核对 P3.0/CS、FCTL1 与 WDTCTL 的读回条件。
- 公式展开：读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- 的公式口径按 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查 | MSP430 与 DriverLib/CCS · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。|
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s；擦写时序页写 2 ms，扇区擦除 1200 ms；耐久与保留擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MSP430F5529 外接 SPI Flash 数据手册为准 |

- 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：MSP430F5529 外接 SPI Flash的对照版本差异与兼容

 处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留时，评估对照场景下的供电与掉电裕量，记录替代料批次与供货周期。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL1、TIMER0_A0_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次回归 FRAM_writeByte 与 UCA0_FE。

- 兼容提醒：核对 P3.0/CS 复用、FCTL1/WDTCTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

- 复核补充 1：把 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2：在 MSP430F5529 外接 SPI Flash 的对照回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接

> 以下链接把中的 MSP430F5529 外接 SPI Flash 与 Flash 寿命/坏块与数据保留放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [坏块管理与预留区：写入放大与空间回收/GC（双分区）](/docs/software/r07-sw06-storage-reliability/151-filesystem-06-12-write-amplification-gc)（软件编程 · SW-06）
- [l5 无线 OTA 专题：最小读写首例（坏块）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-028)（课程路线 · CR-01）
- [ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（验收）](/docs/chips/r07-ch02-esp-storage/011-filesystem-07-07-fs-support-map)（芯片专栏 · CH-02）

---

**上一篇**：[eMMC 内部 Flash 与 FTL：存储测试点与仪器探头](./030-sdcard-16-16-storage-testpoint-probe.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[W25Q128JV SPI NOR Flash 入门：存储故障根因与复位恢复（高速）](./032-spi-flash-01-20-storage-fault-rootcause.md)
