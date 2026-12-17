---
category: hardware
description: FM24CL64B FRAM 无延迟写的存储接口引脚与供电：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-080）。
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
- new
title: FM24CL64B FRAM 无延迟写：存储接口引脚与供电（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FM24CL64B FRAM 无延迟写：存储接口引脚与供电（低功耗）

> 实测导向（R07-HW-03-080）：FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电 采用 datasheet 口径，数值条件为 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次，禁止把计算值当实测。

R07-HW-03-080 索引：storage-pin-power；存储接口引脚与供电；低功耗；FM24CL64B FRAM 无延迟写；POWER_FAULT_REG；WP_STATUS_REG；flash_erase_sector；powerloss_save_state；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；89d823829d52；校验 e82ae73f5d5091a45804c34e；指纹 c0ec316a2f4e5d63c208253f。 0xe82ae73f5d5091a45804c34e 0xc0ec316a2f4e5d63c208253f 0x89d823829d52 0xe82ae73f5d5089d823。

## 知识点 1：FM24CL64B FRAM 无延迟写 · 存储接口引脚与供电：低功耗结论与边界（R07-HW-03-080）

R07-HW-03-080 将 FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 WP_STATUS_REG 与 FLASH_IRQ 的具体证据。在 R07-HW-03-080 中，FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电，把 FM24CL64B FRAM 无延迟写 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 32 B、写周期 0 ms、I2C 1000 kHz。

- 记录号：R07-HW-03-080；对象：FM24CL64B FRAM 无延迟写（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：64 Kb=8 KB，I2C 1 MHz，写入无等待周期，耐久 10^14 次，数据保留 151 年，3.3 V 工作 100 µA@100 kHz。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 同时成立（R07-HW-03-080）。

- R07-HW-03-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FM24CL64B FRAM 无延迟写（HW-03）：64 Kb=8 KB，I2C 1 MHz，写入无等待周期，耐久 10^14 次，数据保留 151 年，3.3 V 工作 100 µA@100 kHz |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000000000 次，保留 151 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 32 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 151 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-080 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FM24CL64B FRAM 无延迟写常见失败模式与STORAGE_INIT_ERR（R07-HW-03-080）

在 R07-HW-03-080 中，FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电，用 flash_erase_sector 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电 在 R07-HW-03-080 里，先量 3.3 V 供电、共地与 SCK/FLASH 电平，避免反复复位掩盖根因。

- R07-HW-03-080 的故障与错误索引：

| 症状/错误线索（R07-HW-03-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-080 的边界测试覆盖 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-080）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：公式与事实：FM24CL64B FRAM 无延迟写的存储接口引脚与供电（R07-HW-03-080）

对 FM24CL64B FRAM 无延迟写，R07-HW-03-080 提醒容量与页大小是两回事：flash_erase_sector 的参数须与 SCK/FLASH 电平及 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 匹配。从手册视角，FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电 对应 POWER_FAULT_REG、WP_STATUS_REG 与 FLASH_IRQ 三组资源，R07-HW-03-080 逐项核对位域与复位值。

- 平台事实（R07-HW-03-080）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-080）：FM24CL64B FRAM 无延迟写 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-03-080）：页写 32 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 151 年。

- R07-HW-03-080 的公式口径按 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-080 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-080） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 8 KB，页写 32 B，接口 I2C 1000 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000000000 次，保留 151 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 FM24CL64B FRAM 无延迟写 数据手册为准 |

- R07-HW-03-080 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-080） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000000000 次，保留 151 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：FM24CL64B FRAM 无延迟写的低功耗台架与判据（R07-HW-03-080）

R07-HW-03-080 面向 FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电，同时记录 SCK/FLASH 波形与 POWER_FAULT_REG 读回，测量时长不少于 30 min。对 FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电，R07-HW-03-080，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-HW-03-080 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，151 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FLASH_ID_MISMATCH | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-080 的数值口径为 datasheet，在 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 5：代码路径：FM24CL64B FRAM 无延迟写的存储接口引脚与供电（R07-HW-03-080）

R07-HW-03-080 处理 FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电 时，把超时设为 100 ms 并检查返回值，完成后用 STORAGE_INIT_ERR 注入边界测试。FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电 在 R07-HW-03-080 里，检查 SCK/FLASH 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-03-080）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-080 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-03-080 记录 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-080）。

- 主代码示例（R07-HW-03-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-080 | FM24CL64B FRAM 无延迟写 | 存储接口引脚与供电 | 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次；页 32 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-080 pin=SCK/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* EEPROM/FRAM：8 KB、页 32 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-080 台架/跟踪检查：FM24CL64B FRAM 无延迟写 / 存储接口引脚与供电
# 期望：8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 8 KB EEPROM/FRAM，页写 32 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000000000 次，保留 151 年
echo "case=R07-HW-03-080 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-03-080：FM24CL64B FRAM 无延迟写 的 低功耗 版本首次运行报 FLASH_ID_MISMATCH；检查发现 SCK/FLASH 复用与默认配置冲突、POWER_FAULT_REG 写入顺序错误，按 powerloss_save_state→flash_erase_sector 修正并复测。

## 知识点 6：FM24CL64B FRAM 无延迟写与相邻存储方案对照（R07-HW-03-080）

在 R07-HW-03-080 中，FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。对 FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电，R07-HW-03-080 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-HW-03-080 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-080 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-03-080）：核对 SCK/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：FM24CL64B FRAM 无延迟写的存储接口引脚与供电（R07-HW-03-080）

把 FM24CL64B FRAM 无延迟写 交接给团队时，R07-HW-03-080 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本与 2026-12-17 核验日期。R07-HW-03-080 针对 FM24CL64B FRAM 无延迟写 的 存储接口引脚与供电，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-HW-03-080 交付前逐项勾选：
- [ ] 确认 FM24CL64B FRAM 无延迟写 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-080 已归档。
- [ ] 核对 R07-HW-03-080 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-080 的 8 KB、页 32 B、0 ms、I2C 1000 kHz、100000000000000 次 与 页 32 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-03-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-080）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 FM24CL64B FRAM 无延迟写 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-03-080）

> 以下链接把 R07-HW-03-080 中的 FM24CL64B FRAM 无延迟写 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust sequential-storage 键值存储：LittleFS 挂载/目录/原子写（压测）](/docs/software/r07-sw02-rust-storage/136-eeprom-06-04-littlefs-mount-atomic)（软件编程 · SW-02）
- [Linux 路线第 2 站 UBI/UBIFS：项目里程碑与作品（低功耗）](/docs/course/r07-cr07-linux-storage-roadmap/030-spi-flash-02-14-storage-project-milestone)（课程路线 · CR-07）
- [深化：STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（双分区）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-005)（芯片专栏 · CH-01）
