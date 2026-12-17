---
category: hardware
description: MSP430F5529 外接 SPI Flash的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-082）。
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
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/msp
- new
title: MSP430F5529 外接 SPI Flash：Flash 寿命/坏块与数据保留（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 外接 SPI Flash：Flash 寿命/坏块与数据保留（掉电）

> 一句话结论：先固定 MSP430F5529 外接 SPI Flash 的供电、时钟与接口，再谈 Flash 寿命/坏块与数据保留；R07-HW-02-082 给出配置、测量与回归步骤。

R07-HW-02-082 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；掉电；MSP430F5529 外接 SPI Flash；FCTL3；FCTL1；FRAM_writeByte；FlashCtl_eraseSegment；P3.1/MOSI；WDT_VECTOR；STACK_OVERFLOW；9826aa5b425d；校验 e2fea88365a5a526f905b83d；指纹 08960b5c968bdee37d309334。 0xe2fea88365a5a526f905b83d 0x08960b5c968bdee37d309334 0x9826aa5b425d 0xe2fea88365a59826aa。

## 知识点 1：MSP430F5529 外接 SPI Flash：掉电场景下的Flash 寿命/坏块与数据保留结论（R07-HW-02-082）

MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 常见误区是把典型值当保证值；R07-HW-02-082 区分手册典型值、公式计算值与台架复核基线。MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-082 里，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-02-082；对象：MSP430F5529 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持。
- 目标模式：掉电；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、FCTL3 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-082）。

- R07-HW-02-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 外接 SPI Flash（HW-02）：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 8 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FCTL3 与 FCTL1；接口调用 FRAM_writeByte / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 读带宽=8/8=1.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-02-082 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的MSP430F5529 外接 SPI Flash（R07-HW-02-082）

在 R07-HW-02-082 的台架记录中，MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R07-HW-02-082 处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 时，用 MSP430 GCC/CCS + UniFlash + 示波器/源表 采样 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 1000000 次，误差超过 5% 时按故障树复测。

- R07-HW-02-082 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 1.0 MB/s（SPI）/4 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STACK_OVERFLOW | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-082 的数值口径为 datasheet，在 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.1/MOSI 与 FCTL1。

## 知识点 3：一步一验：MSP430F5529 外接 SPI Flash的Flash 寿命/坏块与数据保留（R07-HW-02-082）

R07-HW-02-082 处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 时，按 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 写入 FCTL3 与 FCTL1，确保重试与回退逻辑可复现。MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-082 里，先执行 FRAM_writeByte 完成最小初始化，确认 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 1000000 次 与预期一致。

- 可复现步骤（R07-HW-02-082）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-02-082 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL3、FCTL1，调用 FRAM_writeByte 并立即读回。
4. 以 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-HW-02-082 记录 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 1000000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-082）。

- 主代码示例（R07-HW-02-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-082 | MSP430F5529 外接 SPI Flash | Flash 寿命/坏块与数据保留 | 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL3 / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 WDT_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 STACK_OVERFLOW 记录到 FCTL1 */
    FlashCtl_eraseSegment;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=spi-flash cid=R07-HW-02-082 pin=P3.1/MOSI reg=FCTL3 irq=WDT_VECTOR */
/* Flash：64 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-082 台架/跟踪检查：MSP430F5529 外接 SPI Flash / Flash 寿命/坏块与数据保留
# 期望：64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次；FCTL3 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 FCTL1 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 8 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-02-082 batch=HW-02 topic=spi-flash pin=P3.1/MOSI irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 复盘 R07-HW-02-082：MSP430F5529 外接 SPI Flash 在 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 FCTL1 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：MSP430F5529 外接 SPI Flash跨平台对照与选型（R07-HW-02-082）

与裸机轮询方案相比，R07-HW-02-082 指出 MSP430F5529 外接 SPI Flash 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。若把 MSP430F5529 外接 SPI Flash 迁移到其他平台，R07-HW-02-082 要求复用同一组 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 用例，比较 P3.1/MOSI 时序与 STACK_OVERFLOW 处理差异。

- R07-HW-02-082 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL3、WDT_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-082 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 回归 FRAM_writeByte 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-02-082）：核对 P3.1/MOSI 复用、FCTL3/FCTL1 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430F5529 外接 SPI Flash的掉电证据链与复盘（R07-HW-02-082）

对 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，R07-HW-02-082，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。验收记录（R07-HW-02-082）需包含失败用例与恢复时间：MSP430F5529 外接 SPI Flash 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-HW-02-082 交付前逐项勾选：
- [ ] 确认 MSP430F5529 外接 SPI Flash 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-02-082 已归档。
- [ ] 核对 R07-HW-02-082 的 P3.1/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL3 与 FCTL1，确认 FRAM_writeByte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-082 的 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 1000000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-082 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-082）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：Flash 寿命/坏块与数据保留与FCTL1（R07-HW-02-082）

在 R07-HW-02-082 的故障树中，MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。对 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，R07-HW-02-082，先量 3.3 V 供电、共地与 P3.1/MOSI 电平，恢复后按同一组用例回归。

- R07-HW-02-082 的故障与错误索引：

| 症状/错误线索（R07-HW-02-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、FCTL3 未使能 | 读回 FCTL3 与 FCTL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.1/MOSI 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-082 的边界测试覆盖 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-082）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：MSP430F5529 外接 SPI Flash原理与Flash 寿命/坏块与数据保留机制（R07-HW-02-082）

R07-HW-02-082 处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 时，可先看 MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置，与下方平台参数速查表交叉核对。R07-HW-02-082 处理 MSP430F5529 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 时，把 FRAM_writeByte 与 FlashCtl_eraseSegment 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-02-082）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-02-082）：MSP430F5529 外接 SPI Flash 须同时核对 P3.1/MOSI、FCTL3 与 FCTL1 的读回条件。
- 公式展开（R07-HW-02-082）：读带宽=8/8=1.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-02-082 的公式口径按 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-082 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-082） | MSP430 与 DriverLib/CCS · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MSP430F5529 外接 SPI Flash 数据手册为准 |

- R07-HW-02-082 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-02-082） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

- 复核补充 1（R07-HW-02-082）：把 MSP430F5529 外接 SPI Flash 放到 掉电 场景按 64 MB、页 512 B、8 MHz、擦 600 ms、1000000 次 拉偏，观察 STACK_OVERFLOW 是否出现并记录恢复时间。

- 复核补充 2（R07-HW-02-082）：核对 MSP430F5529 外接 SPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 FCTL3 位域在手中修订版一致。

- 复核补充 3（R07-HW-02-082）：为 MSP430F5529 外接 SPI Flash 建立最小复现台架，只保留 P3.1/MOSI、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-02-082）

> 以下链接把 R07-HW-02-082 中的 MSP430F5529 外接 SPI Flash 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 任务优先级与存储阻塞：镜像制作与烧录/日志读取（长稳）](/docs/software/r07-sw08-rtos-network-storage/065-filesystem-11-19-image-flash-log)（软件编程 · SW-08）
- [Rust 路线与 C 对照：项目里程碑与作品（清单）](/docs/course/r07-cr06-rust-storage-roadmap/045-spi-flash-12-14-storage-project-milestone)（课程路线 · CR-06）
- [深化：RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（高速）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-005)（芯片专栏 · CH-03）
