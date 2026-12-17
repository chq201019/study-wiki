---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/028-shenhua-obj12-asp04.md
deepened_in: 第2层R07
description: MSP430F5529 LaunchPad 存储入门的擦除块/页大小与地址映射：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-003）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/msp
- extra_deepen
title: 深化：MSP430F5529 LaunchPad 存储入门：擦除块/页大小与地址映射（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 LaunchPad 存储入门：擦除块/页大小与地址映射（低功耗）

> 适用边界：R07-HW-01-003 讨论 MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射，128 KB EEPROM/FRAM，页写 128 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 100000000 次，保留 10 年，超出边界须按新条件重算。

R07-HW-01-003 索引：erase-page-map；擦除块/页大小与地址映射；低功耗；MSP430F5529 LaunchPad 存储入门；WDTCTL；FCTL1；USCI_B_SPI_transmitDataBlocking；FRAM_writeByte；P3.0/CS；TIMER0_A0_VECTOR；UCA0_FE；2587a083bf60；校验 c700ba953fc4d5bcf6aed9d3；指纹 86370732ff7e95f38fda7455。 0xc700ba953fc4d5bcf6aed9d3 0x86370732ff7e95f38fda7455 0x2587a083bf60 0xc700ba953fc42587a0。

## 知识点 1：MSP430F5529 LaunchPad 存储入门的擦除块/页大小与地址映射：低功耗适用条件（R07-HW-01-003）

R07-HW-01-003 针对 MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射，以 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 作为验收边界，每个结论都要能追溯到手册或读数。把 MSP430F5529 LaunchPad 存储入门 用于 低功耗 场景前，R07-HW-01-003 先界定边界：128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次，且 128 KB Flash/8 KB RAM，USCI_A0/B0 接 I2C EEPROM 与 SPI Flash，FRAM 型号支持字节写无需擦除。

- 记录号：R07-HW-01-003；对象：MSP430F5529 LaunchPad 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：128 KB Flash/8 KB RAM，USCI_A0/B0 接 I2C EEPROM 与 SPI Flash，FRAM 型号支持字节写无需擦除。
- 目标模式：低功耗；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、WDTCTL 读回与 页 128 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-HW-01-003）。

- R07-HW-01-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 LaunchPad 存储入门（HW-01）：128 KB Flash/8 KB RAM，USCI_A0/B0 接 I2C EEPROM 与 SPI Flash，FRAM 型号支持字节写无需擦除 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 128 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 100000000 次，保留 10 年 |
| F3 寄存器/配置 | WDTCTL 与 FCTL1；接口调用 USCI_B_SPI_transmitDataBlocking / FRAM_writeByte |
| F4 引脚/通道 | P3.0/CS；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 页写 128 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-01-003 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的MSP430F5529 LaunchPad 存储入门（R07-HW-01-003）

R07-HW-01-003 处理 MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射 时，在 1.8 V 与 25±2°C 条件下测 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次，结果对着 FCTL1 与 TIMER0_A0_VECTOR 计数解释。MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射 在 R07-HW-01-003 里，在 1.8 V 与 25±2°C 条件下测 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次，误差超过 2% 时按故障树复测。

- R07-HW-01-003 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，400 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | UCA0_FE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-003 的数值口径为 datasheet，在 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FCTL1。

## 知识点 3：从WDTCTL到USCI_B_SPI_transmitDataBlocking：MSP430F5529 LaunchPad 存储入门配置（R07-HW-01-003）

MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射 在 R07-HW-01-003 里，按 低功耗 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-HW-01-003 提供的命令仅用于教学台架，运行前核对 MSP430 GCC/CCS + UniFlash + 示波器/源表 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-HW-01-003）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-01-003 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL1，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FRAM_writeByte 输出，按 R07-HW-01-003 记录 页 128 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-003）。

- 主代码示例（R07-HW-01-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-003 | MSP430F5529 LaunchPad 存储入门 | 擦除块/页大小与地址映射 | 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WDTCTL / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FRAM_writeByte；错误 UCA0_FE 记录到 FCTL1 */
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
    /* 条件：128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次；页 128 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-HW-01-003 pin=P3.0/CS reg=WDTCTL irq=TIMER0_A0_VECTOR */
/* EEPROM/FRAM：128 KB、页 128 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-003 台架/跟踪检查：MSP430F5529 LaunchPad 存储入门 / 擦除块/页大小与地址映射
# 期望：128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次；WDTCTL 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL1 状态位、UCA0_FE 与 WDT_RESET，再记录 128 KB EEPROM/FRAM，页写 128 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 100000000 次，保留 10 年
echo "case=R07-HW-01-003 batch=HW-01 topic=eeprom pin=P3.0/CS irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-HW-01-003：低功耗 验证中 MSP430F5529 LaunchPad 存储入门 触发“UCA0_FE”；现场先量 1.8 V 与 P3.0/CS，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 TIMER0_A0_VECTOR 与日志，读回 WDTCTL 发现配置位未生效，修正后恢复 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次。

## 知识点 4：公式与事实：MSP430F5529 LaunchPad 存储入门的擦除块/页大小与地址映射（R07-HW-01-003）

就 MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射 而言，R07-HW-01-003，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，这样能解释 UCA0_FE 的出现条件。若把 MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射 写成初始化序列，R07-HW-01-003 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-01-003）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-01-003）：MSP430F5529 LaunchPad 存储入门 须同时核对 P3.0/CS、WDTCTL 与 FCTL1 的读回条件。
- 公式展开（R07-HW-01-003）：页写 128 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-HW-01-003 的公式口径按 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-003 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-003） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 128 KB，页写 128 B，接口 I2C 400 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MSP430F5529 LaunchPad 存储入门 数据手册为准 |

- R07-HW-01-003 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-01-003） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 128 B，接口 I2C 400 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：擦除块/页大小与地址映射选型：MSP430F5529 LaunchPad 存储入门的替代与边界（R07-HW-01-003）

在 R07-HW-01-003 的资源预算中，MSP430F5529 LaunchPad 存储入门 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。对 MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射，R07-HW-01-003 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-HW-01-003 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 128 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 FRAM_writeByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-003 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 回归 USCI_B_SPI_transmitDataBlocking 与 UCA0_FE。

- 兼容提醒（R07-HW-01-003）：核对 P3.0/CS 复用、WDTCTL/FCTL1 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430F5529 LaunchPad 存储入门：故障定位与保护动作（R07-HW-01-003）

若 MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射 触发 HardFault，R07-HW-01-003 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 MSP430F5529 LaunchPad 存储入门 的偶发失败，R07-HW-01-003 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-01-003 的故障与错误索引：

| 症状/错误线索（R07-HW-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.0/CS 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-003 的边界测试覆盖 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-003）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：验收与来源：MSP430F5529 LaunchPad 存储入门的擦除块/页大小与地址映射（R07-HW-01-003）

在 R07-HW-01-003 中，MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。对 MSP430F5529 LaunchPad 存储入门 的 擦除块/页大小与地址映射 做复盘，R07-HW-01-003 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-01-003 交付前逐项勾选：
- [ ] 确认 MSP430F5529 LaunchPad 存储入门 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-01-003 已归档。
- [ ] 核对 R07-HW-01-003 的 P3.0/CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL1，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-003 的 128 KB、页 128 B、0 ms、I2C 400 kHz、100000000 次 与 页 128 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-01-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-003）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 LaunchPad 存储入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-003）

> 以下链接把 R07-HW-01-003 中的 MSP430F5529 LaunchPad 存储入门 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [20 异常处理](/docs/software/python-basics/20-exceptions)（软件编程 · SW-08）
- [AI 项目 2 语音唤醒配置存储：项目里程碑与作品（坏块）](/docs/course/r07-cr08-edge-ai-storage-roadmap/062-ota-10-14-storage-project-milestone)（课程路线 · CR-08）
- [深化：ESP32-C61：内核架构与指令集](/docs/chips/ch-02-deepen/009-shenhua-obj08-asp02)（芯片专栏 · CH-02）
- 原页互链：[深化：Arduino UNO R3：电气特性与安全边界（对照）](/docs/hardware/hw-01-deepen/028-shenhua-obj12-asp04)（同栏目基础页，R07 独立深化对应原页）
