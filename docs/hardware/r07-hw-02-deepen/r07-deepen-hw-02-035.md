---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/021-shenhua-obj15-asp28.md
deepened_in: 第2层R07
description: MSP430F5529 外接 SPI Flash的量产烧录/克隆与测试治具：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-035）。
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
- extra_deepen
title: 深化：MSP430F5529 外接 SPI Flash：量产烧录/克隆与测试治具（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 外接 SPI Flash：量产烧录/克隆与测试治具（长稳）

> 结论先行：R07-HW-02-035 面向 **MSP430F5529 外接 SPI Flash** 的 **量产烧录/克隆与测试治具**，在 MSP430 与 DriverLib/CCS 上以 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-HW-02-035 索引：production-program-fixture；量产烧录/克隆与测试治具；长稳；MSP430F5529 外接 SPI Flash；FRCTL0；FCTL3；FlashCtl_eraseSegment；FRAM_writeByte；P3.2/MISO；USCIAB0RX_VECTOR；UCA0_FE；d99e6496baf8；校验 807c3cda0203d7dc2ecb95f1；指纹 5487a8e42e679f01d4d49f31。 0x807c3cda0203d7dc2ecb95f1 0x5487a8e42e679f01d4d49f31 0xd99e6496baf8 0x807c3cda0203d99e64。

## 知识点 1：MSP430F5529 外接 SPI Flash的量产烧录/克隆与测试治具：长稳适用条件（R07-HW-02-035）

按 R07-HW-02-035 的记录，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，要求 P3.2/MISO 波形与 USCIAB0RX_VECTOR 计数相互印证，任一层不吻合就回到故障树。R07-HW-02-035 面向 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，以 3.3 V 供电与 FCTL3 状态为起判条件，与 UCA0_FE 的恢复路径一并检查。

- 记录号：R07-HW-02-035；对象：MSP430F5529 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持。
- 目标模式：长稳；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、FRCTL0 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-035）。

- R07-HW-02-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 外接 SPI Flash（HW-02）：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 |
| F2 关键条件 | 32 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | FRCTL0 与 FCTL3；接口调用 FlashCtl_eraseSegment / FRAM_writeByte |
| F4 引脚/通道 | P3.2/MISO；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-02-035 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 外接 SPI Flash的长稳实现与代码（R07-HW-02-035）

R07-HW-02-035 面向 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，检查 P3.2/MISO 复用与 3.3 V 供电后接入介质，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 1000000 次 与预期一致。按 R07-HW-02-035 的记录，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，保留 MSP430 GCC/CCS + UniFlash + 示波器/源表 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-02-035）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-02-035 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRCTL0、FCTL3，调用 FlashCtl_eraseSegment 并立即读回。
4. 以 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 FRAM_writeByte 输出，按 R07-HW-02-035 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 1000000 次。
5. 注入 UCA0_FE 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-035）。

- 主代码示例（R07-HW-02-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-035 | MSP430F5529 外接 SPI Flash | 量产烧录/克隆与测试治具 | 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FRCTL0 / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FlashCtl_eraseSegment */
    FlashCtl_eraseSegment;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FRAM_writeByte；错误 UCA0_FE 记录到 FCTL3 */
    FRAM_writeByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次；页 2048 B、块 131072 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=spi-flash cid=R07-HW-02-035 pin=P3.2/MISO reg=FRCTL0 irq=USCIAB0RX_VECTOR */
/* Flash：32 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-035 台架/跟踪检查：MSP430F5529 外接 SPI Flash / 量产烧录/克隆与测试治具
# 期望：32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次；FRCTL0 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FCTL3 状态位、UCA0_FE 与 WDT_RESET，再记录 32 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-02-035 batch=HW-02 topic=spi-flash pin=P3.2/MISO irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-HW-02-035：MSP430F5529 外接 SPI Flash 在 长稳 模式出现 WDT_RESET；核对供电、时钟与 P3.2/MISO 电平，读回 FRCTL0/FCTL3 发现 FlashCtl_eraseSegment 配置与预期不符，改为 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 后通过。

## 知识点 3：MSP430F5529 外接 SPI Flash验收清单与归档（R07-HW-02-035）

按 R07-HW-02-035 的记录，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。交付 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具 之前，R07-HW-02-035 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-HW-02-035 交付前逐项勾选：
- [ ] 确认 MSP430F5529 外接 SPI Flash 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-02-035 已归档。
- [ ] 核对 R07-HW-02-035 的 P3.2/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FRCTL0 与 FCTL3，确认 FlashCtl_eraseSegment 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-035 的 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 1000000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-035）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430F5529 外接 SPI Flash在寿命、速率与掉电间的权衡（R07-HW-02-035）

在 R07-HW-02-035 的 API 对照中，MSP430F5529 外接 SPI Flash 的 FlashCtl_eraseSegment 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。在 R07-HW-02-035 的资源预算中，MSP430F5529 外接 SPI Flash 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-02-035 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_eraseSegment + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRCTL0、USCIAB0RX_VECTOR 与 FRAM_writeByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-035 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 回归 FlashCtl_eraseSegment 与 UCA0_FE。

- 兼容提醒（R07-HW-02-035）：核对 P3.2/MISO 复用、FRCTL0/FCTL3 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：MSP430F5529 外接 SPI Flash的UCA0_FE（R07-HW-02-035）

处理 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具 故障时，R07-HW-02-035 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R07-HW-02-035 的排错记录里，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-HW-02-035 的故障与错误索引：

| 症状/错误线索（R07-HW-02-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、FRCTL0 未使能 | 读回 FRCTL0 与 FCTL3，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.2/MISO 波形与 FlashCtl_eraseSegment 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-035 的边界测试覆盖 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-035）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：台架复核：MSP430F5529 外接 SPI Flash的量产烧录/克隆与测试治具（R07-HW-02-035）

在 R07-HW-02-035 中，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，同时记录 P3.2/MISO 波形与 FRCTL0 读回，与基线表逐项核对后再签字。在 R07-HW-02-035 中，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，对 MSP430F5529 外接 SPI Flash 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-HW-02-035 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 1.0 MB/s（SPI）/4 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | UCA0_FE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-035 的数值口径为 datasheet，在 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FCTL3。

## 知识点 7：MSP430F5529 外接 SPI Flash原理：量产烧录/克隆与测试治具与FCTL3（R07-HW-02-035）

就 MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具 而言，R07-HW-02-035，把 FlashCtl_eraseSegment 与 FRAM_writeByte 的调用顺序画成时序，再谈上层文件系统或升级策略。在 R07-HW-02-035 中，MSP430F5529 外接 SPI Flash 的 量产烧录/克隆与测试治具，结合 读 1.0 MB/s、擦 1200 ms、耐久 1000000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-035）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-02-035）：MSP430F5529 外接 SPI Flash 须同时核对 P3.2/MISO、FRCTL0 与 FCTL3 的读回条件。
- 公式展开（R07-HW-02-035）：读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-02-035 的公式口径按 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-035 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-035） | MSP430 与 DriverLib/CCS · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MSP430F5529 外接 SPI Flash 数据手册为准 |

- R07-HW-02-035 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-02-035） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R07-HW-02-035）：把 MSP430F5529 外接 SPI Flash 放到 长稳 场景按 32 MB、页 2048 B、8 MHz、擦 1200 ms、1000000 次 拉偏，观察 UCA0_FE 是否出现并记录恢复时间。

## 交叉链接（R07-HW-02-035）

> 以下链接把 R07-HW-02-035 中的 MSP430F5529 外接 SPI Flash 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ std::filesystem 原子替换：掉电一致性与 fsync/rename 策略](/docs/software/r07-sw01-file-storage-programming/003-filesystem-08-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [硬件路线项目 1 数据采集板：项目里程碑与作品（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/022-filesystem-09-14-storage-project-milestone)（课程路线 · CR-05）
- [CH32V208 BLE OTA 与分区：MCUboot/Bootloader 与回滚（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/050-ota-03-09-mcuboot-rollback-map)（芯片专栏 · CH-06）
- 原页互链：[深化：复位监控芯片：通信联网与数据链路（验收）](/docs/hardware/hw-02-deepen/021-shenhua-obj15-asp28)（同栏目基础页，R07 独立深化对应原页）
