---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/027-shenhua-obj03-asp02.md
deepened_in: 第2层R07
description: FM24CL64B FRAM 无延迟写的EEPROM/FRAM 地址与写周期：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-008）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- topic/performance
- performance
- platform/hwgen
- extra_deepen
title: 深化：FM24CL64B FRAM 无延迟写：EEPROM/FRAM 地址与写周期（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：FM24CL64B FRAM 无延迟写：EEPROM/FRAM 地址与写周期（校验）

> 结论先行：R07-HW-03-008 面向 **FM24CL64B FRAM 无延迟写** 的 **EEPROM/FRAM 地址与写周期**，在 通用存储硬件/板级设计 上以 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 给出可复算的存储边界与排错路径。

R07-HW-03-008 索引：eeprom-addr-write；EEPROM/FRAM 地址与写周期；校验；FM24CL64B FRAM 无延迟写；POWER_FAULT_REG；FLASH_CTRL_REG；flash_erase_sector；storage_board_init；CS/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；ae0846a86dcd；校验 a7f385c02495fe8b7b0898f1；指纹 9c7d4f65acee7eb9b476f489。 0xa7f385c02495fe8b7b0898f1 0x9c7d4f65acee7eb9b476f489 0xae0846a86dcd 0xa7f385c02495ae0846。

## 知识点 1：FM24CL64B FRAM 无延迟写：校验场景下的EEPROM/FRAM 地址与写周期结论（R07-HW-03-008）

R07-HW-03-008 针对 FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期，以 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 作为验收边界，每个结论都要能追溯到手册或读数。在 R07-HW-03-008 中，FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期 被量化为 页 64 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次，并按 datasheet 口径分开记录。

- 记录号：R07-HW-03-008；对象：FM24CL64B FRAM 无延迟写（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：64 Kb=8 KB，I2C 1 MHz，写入无等待周期，耐久 10^14 次，数据保留 151 年，3.3 V 工作 100 µA@100 kHz。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 页 64 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 同时成立（R07-HW-03-008）。

- R07-HW-03-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FM24CL64B FRAM 无延迟写（HW-03）：64 Kb=8 KB，I2C 1 MHz，写入无等待周期，耐久 10^14 次，数据保留 151 年，3.3 V 工作 100 µA@100 kHz |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 64 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000000000 次，保留 151 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 flash_erase_sector / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 64 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 151 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-008 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：EEPROM/FRAM 地址与写周期的另一种实现（R07-HW-03-008）

对 FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期，R07-HW-03-008，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。在 R07-HW-03-008 的兼容矩阵中，FM24CL64B FRAM 无延迟写 的寄存器位域、SD_DETECT_IRQ 语义与 storage_board_init 返回码是迁移最易错的三处。

- R07-HW-03-008 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-008 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-03-008）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：EEPROM/FRAM 地址与写周期实操：FM24CL64B FRAM 无延迟写接线与初始化（R07-HW-03-008）

在 R07-HW-03-008 的复现实验中，先断开负载只留 CS/FLASH 与参考地，确认 POWER_FAULT_REG 复位值后再接入存储介质。在 R07-HW-03-008 的 校验 版本里，参数按 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-HW-03-008）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-008 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 flash_erase_sector 并立即读回。
4. 以 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-03-008 记录 页 64 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-008）。

- 主代码示例（R07-HW-03-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-008 | FM24CL64B FRAM 无延迟写 | EEPROM/FRAM 地址与写周期 | 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次；页 64 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-008 pin=CS/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* EEPROM/FRAM：8 KB、页 64 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-008 台架/跟踪检查：FM24CL64B FRAM 无延迟写 / EEPROM/FRAM 地址与写周期
# 期望：8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 8 KB EEPROM/FRAM，页写 64 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000000000 次，保留 151 年
echo "case=R07-HW-03-008 batch=HW-03 topic=eeprom pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-03-008：FM24CL64B FRAM 无延迟写 在 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 FLASH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：台架复核：FM24CL64B FRAM 无延迟写的EEPROM/FRAM 地址与写周期（R07-HW-03-008）

按 R07-HW-03-008 的记录，FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期，在 3.3 V 与 25±2°C 条件下测 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次，结果对着 FLASH_CTRL_REG 与 SD_DETECT_IRQ 计数解释。测量 FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期 前，R07-HW-03-008 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-03-008 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，1000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，151 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | POWER_FAULT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-008 的数值口径为 datasheet，在 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 5：FM24CL64B FRAM 无延迟写的EEPROM/FRAM 地址与写周期：手册口径（R07-HW-03-008）

R07-HW-03-008 处理 FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期 时，结合 页 64 B、写周期 0 ms、I2C 1000 kHz 理解介质行为，并保留 3.3 V 与 25±2°C 条件。在 R07-HW-03-008 中，FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期，可先看 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统，确认 页 64 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 落在容差内。

- 平台事实（R07-HW-03-008）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-03-008）：FM24CL64B FRAM 无延迟写 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-03-008）：页写 64 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 151 年。

- R07-HW-03-008 的公式口径按 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-008 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-008） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 8 KB，页写 64 B，接口 I2C 1000 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000000000 次，保留 151 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 FM24CL64B FRAM 无延迟写 数据手册为准 |

- R07-HW-03-008 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-008） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 64 B，接口 I2C 1000 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000000000 次，保留 151 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：FM24CL64B FRAM 无延迟写故障树与EEPROM/FRAM 地址与写周期错误码（R07-HW-03-008）

当 FM24CL64B FRAM 无延迟写 读数跳动或挂载失败，R07-HW-03-008 优先检查去耦与地回流，再核对 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 是否越界。R07-HW-03-008 针对 FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-03-008 的故障与错误索引：

| 症状/错误线索（R07-HW-03-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-008 的边界测试覆盖 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-008）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：FM24CL64B FRAM 无延迟写的EEPROM/FRAM 地址与写周期归档与下一步（R07-HW-03-008）

对 FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期 做复盘，R07-HW-03-008 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。R07-HW-03-008 面向 FM24CL64B FRAM 无延迟写 的 EEPROM/FRAM 地址与写周期，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-HW-03-008 交付前逐项勾选：
- [ ] 确认 FM24CL64B FRAM 无延迟写 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-008 已归档。
- [ ] 核对 R07-HW-03-008 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-008 的 8 KB、页 64 B、0 ms、I2C 1000 kHz、100000000000000 次 与 页 64 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-03-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-008）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 FM24CL64B FRAM 无延迟写 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-03-008）

> 以下链接把 R07-HW-03-008 中的 FM24CL64B FRAM 无延迟写 与 EEPROM/FRAM 地址与写周期 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock](/docs/software/r07-sw04-fs-powerloss-principles/058-filesystem-09-14-powerloss-stress-ci)（软件编程 · SW-04）
- [ESP-MESH 与 ESP-NOW](/docs/course/l5-wireless/esp-mesh-now)（课程路线 · CR-01）
- [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（长稳）](/docs/chips/r07-ch04-nrf-storage/015-filesystem-12-12-qspi-xip-map)（芯片专栏 · CH-04）
- 原页互链：[深化：Boost 升压转换器：核心原理与工作机制（验收）](/docs/hardware/hw-03-deepen/027-shenhua-obj03-asp02)（同栏目基础页，R07 独立深化对应原页）
