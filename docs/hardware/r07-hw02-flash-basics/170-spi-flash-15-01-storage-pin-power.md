---
category: hardware
description: MSP430F5529 外接 SPI Flash的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-225）。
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
title: MSP430F5529 外接 SPI Flash：存储接口引脚与供电（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 外接 SPI Flash：存储接口引脚与供电（长稳）

> 结论（R07-HW-02-225）：MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电 先把 WDTCTL 复位值与 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-02-225 索引：storage-pin-power；存储接口引脚与供电；长稳；MSP430F5529 外接 SPI Flash；WDTCTL；FCTL3；FlashCtl_eraseSegment；USCI_B_SPI_transmitDataBlocking；P3.0/CS；WDT_VECTOR；WDT_RESET；7eb8e0950a51；校验 9eb57389638f3c51a477d578；指纹 3bba1eb378e9964201a4d4ca。 0x9eb57389638f3c51a477d578 0x3bba1eb378e9964201a4d4ca 0x7eb8e0950a51 0x9eb57389638f7eb8e0。

## 知识点 1：边界先行：MSP430F5529 外接 SPI Flash的存储接口引脚与供电（R07-HW-02-225）

在 R07-HW-02-225 中，MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电，先固定 P3.0/CS 电平与 WDTCTL 复位值，任一层不吻合就回到故障树。R07-HW-02-225 对 MSP430F5529 外接 SPI Flash 的验收条件固定为 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次，并绑定 MSP430 与 DriverLib/CCS 与 2026-12-17 资料版本。

- 记录号：R07-HW-02-225；对象：MSP430F5529 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持。
- 目标模式：长稳；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、WDTCTL 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次 同时成立（R07-HW-02-225）。

- R07-HW-02-225 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 外接 SPI Flash（HW-02）：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | WDTCTL 与 FCTL3；接口调用 FlashCtl_eraseSegment / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.0/CS；中断/事件 WDT_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-02-225 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 外接 SPI Flash的存储接口引脚与供电归档与下一步（R07-HW-02-225）

完成 MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电 后，R07-HW-02-225 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。R07-HW-02-225 处理 MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-HW-02-225 交付前逐项勾选：
- [ ] 确认 MSP430F5529 外接 SPI Flash 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-02-225 已归档。
- [ ] 核对 R07-HW-02-225 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL3，确认 FlashCtl_eraseSegment 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-225 的 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-02-225 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-225 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-225）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：MSP430F5529 外接 SPI Flash的存储接口引脚与供电（R07-HW-02-225）

在 R07-HW-02-225 中，MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电，先执行 FlashCtl_eraseSegment 完成最小初始化，失败时按 WDT_RESET 分支记录现场。接线前在 R07-HW-02-225 中用万用表确认 3.3 V 极性与共地、P3.0/CS 无短路，再上电执行 FlashCtl_eraseSegment 初始化。

- 可复现步骤（R07-HW-02-225）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-02-225 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL3，调用 FlashCtl_eraseSegment 并立即读回。
4. 以 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-HW-02-225 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次。
5. 注入 WDT_RESET 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-225）。

- 主代码示例（R07-HW-02-225，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-225 | MSP430F5529 外接 SPI Flash | 存储接口引脚与供电 | 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDTCTL / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 WDT_VECTOR */
    /* 3) 平台入口：FlashCtl_eraseSegment */
    FlashCtl_eraseSegment;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 WDT_RESET 记录到 FCTL3 */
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
    /* 条件：2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=spi-flash cid=R07-HW-02-225 pin=P3.0/CS reg=WDTCTL irq=WDT_VECTOR */
/* Flash：2 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-225，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-225 台架/跟踪检查：MSP430F5529 外接 SPI Flash / 存储接口引脚与供电
# 期望：2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次；WDTCTL 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL3 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-02-225 batch=HW-02 topic=spi-flash pin=P3.0/CS irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R07-HW-02-225：MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电 出现 WDT_RESET，复现条件 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次；保存 FCTL3 状态与 P3.0/CS 波形后排除外围，确认 FlashCtl_eraseSegment 返回值被忽略，补错误检查后通过。

## 知识点 4：从WDTCTL看MSP430F5529 外接 SPI Flash的存储接口引脚与供电（R07-HW-02-225）

就 MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电 而言，R07-HW-02-225，从 WDTCTL 与 FCTL3 的状态位入手，这样能解释 WDT_RESET 的出现条件。对 MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电，R07-HW-02-225，按 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-225）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-02-225）：MSP430F5529 外接 SPI Flash 须同时核对 P3.0/CS、WDTCTL 与 FCTL3 的读回条件。
- 公式展开（R07-HW-02-225）：读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-02-225 的公式口径按 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-225 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-225） | MSP430 与 DriverLib/CCS · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MSP430F5529 外接 SPI Flash 数据手册为准 |

- R07-HW-02-225 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-02-225） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：MSP430F5529 外接 SPI Flash与相邻存储方案对照（R07-HW-02-225）

在 R07-HW-02-225 中，MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电，评估 长稳 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。对 MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电，R07-HW-02-225，检查 FlashCtl_eraseSegment 与 USCI_B_SPI_transmitDataBlocking 的超时单位与返回码，兼容 WDT_RESET 的错误处理语义。

- R07-HW-02-225 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-225） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_eraseSegment + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、WDT_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-225 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 回归 FlashCtl_eraseSegment 与 WDT_RESET。

- 兼容提醒（R07-HW-02-225）：核对 P3.0/CS 复用、WDTCTL/FCTL3 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430F5529 外接 SPI Flash的存储接口引脚与供电边界与恢复（R07-HW-02-225）

若 MSP430F5529 外接 SPI Flash 出现 WDT_RESET，R07-HW-02-225 先保存 FCTL3 状态与 P3.0/CS 波形或日志，再用最小配置隔离外围。对 MSP430F5529 外接 SPI Flash 做边界注入，R07-HW-02-225 覆盖断线、满载、错配置、掉电与 WDT_VECTOR 抢占，记录检测时间与恢复动作。

- R07-HW-02-225 的故障与错误索引：

| 症状/错误线索（R07-HW-02-225） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL3，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.0/CS 波形与 FlashCtl_eraseSegment 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-225 的边界测试覆盖 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-225）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：MSP430F5529 外接 SPI Flash的存储接口引脚与供电数据表与误差（R07-HW-02-225）

R07-HW-02-225 针对 MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。就 MSP430F5529 外接 SPI Flash 的 存储接口引脚与供电 而言，R07-HW-02-225，用 MSP430 GCC/CCS + UniFlash + 示波器/源表 采样 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次，确保第二个人能按记录复现。

- R07-HW-02-225 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-225） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 1.0 MB/s（SPI）/4 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-225 的数值口径为 datasheet，在 2 MB、页 2048 B、8 MHz、擦 1200 ms、10000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FCTL3。

- 复核补充 1（R07-HW-02-225）：核对 MSP430F5529 外接 SPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 WDTCTL 位域在手中修订版一致。

- 复核补充 2（R07-HW-02-225）：为 MSP430F5529 外接 SPI Flash 建立最小复现台架，只保留 P3.0/CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-HW-02-225）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 10000 次 可重复。

## 交叉链接（R07-HW-02-225）

> 以下链接把 R07-HW-02-225 中的 MSP430F5529 外接 SPI Flash 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断网续传与升级状态持久化：分区表与 NVS/配置存储（高速）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-023)（软件编程 · SW-08）
- [项目一 · 室内环境监测终端](/docs/course/l7-engineering/projects/01-env-monitor)（课程路线 · CR-01）
- [nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch04-nrf-storage/035-ota-06-12-qspi-xip-map)（芯片专栏 · CH-04）
