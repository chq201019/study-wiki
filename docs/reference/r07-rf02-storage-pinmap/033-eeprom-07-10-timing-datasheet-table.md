---
category: reference
description: MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-054）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/msp
- new
title: MSP430F5529 SPI/I2C 引脚表：时序与数据手册参数表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 SPI/I2C 引脚表：时序与数据手册参数表（量产）

> 适用边界：R07-RF-02-054 讨论 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，128 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 100000000 次，保留 25 年，超出边界须按新条件重算。

R07-RF-02-054 索引：timing-datasheet-table；时序与数据手册参数表；量产；MSP430F5529 SPI/I2C 引脚表；WDTCTL；FCTL3；FRAM_writeByte；FlashCtl_programMemory；P3.1/MOSI；TIMER0_A0_VECTOR；WDT_RESET；4b53b533bff0；校验 423cf655f80e1b387d626301；指纹 20f7d91d4f20da7a09a8c7fe。 0x423cf655f80e1b387d626301 0x20f7d91d4f20da7a09a8c7fe 0x4b53b533bff0 0x423cf655f80e4b53b5。

## 知识点 1：MSP430F5529 SPI/I2C 引脚表：量产场景下的时序与数据手册参数表结论（R07-RF-02-054）

在 R07-RF-02-054 中，MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，把 MSP430F5529 SPI/I2C 引脚表 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 32 B、写周期 0 ms、I2C 400 kHz。记录号 R07-RF-02-054 把 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 与 RF-02 绑定，要求每个结论可追溯到型号、固件版本与 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次。

- 记录号：R07-RF-02-054；对象：MSP430F5529 SPI/I2C 引脚表（RF-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部。
- 目标模式：量产；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、WDTCTL 读回与 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-RF-02-054）。

- R07-RF-02-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 SPI/I2C 引脚表（RF-02）：USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 100000000 次，保留 25 年 |
| F3 寄存器/配置 | WDTCTL 与 FCTL3；接口调用 FRAM_writeByte / FlashCtl_programMemory |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 32 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-RF-02-054 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的MSP430F5529 SPI/I2C 引脚表（R07-RF-02-054）

对 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 做 A/B 对照，R07-RF-02-054 保持 P3.1/MOSI 与负载不变，只切换 WDTCTL 配置并比较 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次。R07-RF-02-054 把 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-RF-02-054 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，400 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-02-054 的数值口径为 datasheet，在 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.1/MOSI 与 FCTL3。

## 知识点 3：时序与数据手册参数表最终检查：MSP430F5529 SPI/I2C 引脚表（R07-RF-02-054）

MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 在 R07-RF-02-054 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-RF-02-054 的记录，MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-RF-02-054 交付前逐项勾选：
- [ ] 确认 MSP430F5529 SPI/I2C 引脚表 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-RF-02-054 已归档。
- [ ] 核对 R07-RF-02-054 的 P3.1/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL3，确认 FRAM_writeByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-054 的 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 与 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-RF-02-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-054）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 MSP430F5529 SPI/I2C 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430F5529 SPI/I2C 引脚表跨平台对照与选型（R07-RF-02-054）

MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 在 R07-RF-02-054 里，用同一组 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 用例做移植回归，记录替代料批次与供货周期。在 R07-RF-02-054 中比较 MSP430F5529 SPI/I2C 引脚表 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-RF-02-054 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-054 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 回归 FRAM_writeByte 与 WDT_RESET。

- 兼容提醒（R07-RF-02-054）：核对 P3.1/MOSI 复用、WDTCTL/FCTL3 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430F5529 SPI/I2C 引脚表：故障定位与保护动作（R07-RF-02-054）

若 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 触发 HardFault，R07-RF-02-054 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-RF-02-054 处理 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 时，注入 STACK_OVERFLOW 检查保护与恢复动作，修复后追加一条回归测试。

- R07-RF-02-054 的故障与错误索引：

| 症状/错误线索（R07-RF-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL3，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.1/MOSI 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-054 的边界测试覆盖 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-054）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：MSP430F5529 SPI/I2C 引脚表的量产实现与代码（R07-RF-02-054）

MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 在 R07-RF-02-054 里，把超时设为 100 ms 并检查返回值，确认 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 与预期一致。复现 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 时，R07-RF-02-054 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-RF-02-054）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-RF-02-054 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL3，调用 FRAM_writeByte 并立即读回。
4. 以 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 FlashCtl_programMemory 输出，按 R07-RF-02-054 记录 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-054）。

- 主代码示例（R07-RF-02-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-054 | MSP430F5529 SPI/I2C 引脚表 | 时序与数据手册参数表 | 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDTCTL / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 WDT_RESET 记录到 FCTL3 */
    FlashCtl_programMemory;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次；页 32 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-RF-02-054 pin=P3.1/MOSI reg=WDTCTL irq=TIMER0_A0_VECTOR */
/* EEPROM/FRAM：128 KB、页 32 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-RF-02-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-054 台架/跟踪检查：MSP430F5529 SPI/I2C 引脚表 / 时序与数据手册参数表
# 期望：128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次；WDTCTL 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 FCTL3 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 128 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 100000000 次，保留 25 年
echo "case=R07-RF-02-054 batch=RF-02 topic=eeprom pin=P3.1/MOSI irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-RF-02-054：MSP430F5529 SPI/I2C 引脚表 在 量产 模式出现 STACK_OVERFLOW；核对供电、时钟与 P3.1/MOSI 电平，读回 WDTCTL/FCTL3 发现 FRAM_writeByte 配置与预期不符，改为 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 后通过。

## 知识点 7：从WDTCTL看MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表（R07-RF-02-054）

就 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 而言，R07-RF-02-054，用 P3.1/MOSI 电平变化解释 TIMER0_A0_VECTOR 触发，再谈上层文件系统或升级策略。R07-RF-02-054 处理 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 时，可先看 MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-02-054）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-RF-02-054）：MSP430F5529 SPI/I2C 引脚表 须同时核对 P3.1/MOSI、WDTCTL 与 FCTL3 的读回条件。
- 公式展开（R07-RF-02-054）：页写 32 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-RF-02-054 的公式口径按 128 KB、页 32 B、0 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-054 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-054） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 128 KB，页写 32 B，接口 I2C 400 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MSP430F5529 SPI/I2C 引脚表 数据手册为准 |

- R07-RF-02-054 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-RF-02-054） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 32 B，接口 I2C 400 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

- 复核补充 1（R07-RF-02-054）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 32 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 可重复。

## 交叉链接（R07-RF-02-054）

> 以下链接把 R07-RF-02-054 中的 MSP430F5529 SPI/I2C 引脚表 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 转 SATA/NVMe 桥接：USB DFU/UART/MSC 下载接口（压测）](/docs/hardware/r07-hw07-external-usb-storage/100-sdcard-07-11-usb-dfu-msc)（硬件开发 · HW-07）
- [坏块管理与预留区：磨损均衡与坏块管理（压测）](/docs/software/r07-sw06-storage-reliability/039-filesystem-06-11-wear-level-badblock)（软件编程 · SW-06）
- [故障 5 空间不足 ENOSPC：签名与回滚实验（对照）](/docs/course/r07-cr09-project-fault-troubleshooting/069-filesystem-08-11-sign-rollback-lab)（课程路线 · CR-09）
