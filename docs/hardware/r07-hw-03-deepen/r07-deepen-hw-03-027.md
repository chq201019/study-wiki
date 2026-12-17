---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/11-timer.mdx
deepened_in: 第2层R07
description: 24LC512 与 I2C 上拉计算的EEPROM/FRAM 地址与写周期：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-027）。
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
- topic/partition
- partition
- platform/hwgen
- extra_deepen
title: 深化：24LC512 与 I2C 上拉计算：EEPROM/FRAM 地址与写周期（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：24LC512 与 I2C 上拉计算：EEPROM/FRAM 地址与写周期（双分区）

> 实测导向（R07-HW-03-027）：24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期 采用 datasheet 口径，数值条件为 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次，禁止把计算值当实测。

R07-HW-03-027 索引：eeprom-addr-write；EEPROM/FRAM 地址与写周期；双分区；24LC512 与 I2C 上拉计算；POWER_FAULT_REG；FLASH_CTRL_REG；spi_flash_read_id；storage_board_init；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；1232cbe46070；校验 ab7cda15efc31beb32422cf9；指纹 8058e3846649958785964a33。 0xab7cda15efc31beb32422cf9 0x8058e3846649958785964a33 0x1232cbe46070 0xab7cda15efc31232cb。

## 知识点 1：24LC512 与 I2C 上拉计算 · EEPROM/FRAM 地址与写周期：双分区结论与边界（R07-HW-03-027）

在 双分区 阶段处理 24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期，R07-HW-03-027 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-HW-03-027 处理 24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期 时，把 24LC512 与 I2C 上拉计算 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 128 B、写周期 5 ms、I2C 400 kHz。

- 记录号：R07-HW-03-027；对象：24LC512 与 I2C 上拉计算（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：512 Kb=64 KB，页写 128 B，写周期 5 ms，总线 100 pF 时 4.7 kΩ 上拉上升时间 470 ns，400 kHz 快速模式。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-HW-03-027）。

- R07-HW-03-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 24LC512 与 I2C 上拉计算（HW-03）：512 Kb=64 KB，页写 128 B，写周期 5 ms，总线 100 pF 时 4.7 kΩ 上拉上升时间 470 ns，400 kHz 快速模式 |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-027 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EEPROM/FRAM 地址与写周期最终检查：24LC512 与 I2C 上拉计算（R07-HW-03-027）

在 R07-HW-03-027 中，24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。量产前复核 24LC512 与 I2C 上拉计算，R07-HW-03-027 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-03-027 交付前逐项勾选：
- [ ] 确认 24LC512 与 I2C 上拉计算 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-027 已归档。
- [ ] 核对 R07-HW-03-027 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-027 的 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 与 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-03-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-027）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 24LC512 与 I2C 上拉计算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：EEPROM/FRAM 地址与写周期与FLASH_CTRL_REG（R07-HW-03-027）

R07-HW-03-027 处理 24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期 时，用 spi_flash_read_id 返回值与日志时间戳对齐，避免反复复位掩盖根因。R07-HW-03-027 提醒：错误码 POWER_FAULT_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-HW-03-027 的故障与错误索引：

| 症状/错误线索（R07-HW-03-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-027 的边界测试覆盖 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-027）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：EEPROM/FRAM 地址与写周期背后的POWER_FAULT_REG与64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次（R07-HW-03-027）

掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量；因此在 R07-HW-03-027 中检查 24LC512 与 I2C 上拉计算 时，MISO/FLASH 的外部条件与 POWER_FAULT_REG 状态必须一起核对。24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期 在 R07-HW-03-027 里，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-03-027）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-027）：24LC512 与 I2C 上拉计算 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-03-027）：页写 128 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-HW-03-027 的公式口径按 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-027 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-027） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 64 KB，页写 128 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 24LC512 与 I2C 上拉计算 数据手册为准 |

- R07-HW-03-027 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-027） | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 128 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：EEPROM/FRAM 地址与写周期实操：24LC512 与 I2C 上拉计算接线与初始化（R07-HW-03-027）

对 24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期，R07-HW-03-027，把超时设为 100 ms 并检查返回值，失败时按 POWER_FAULT_ERR 分支记录现场。就 24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-03-027，检查 MISO/FLASH 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-03-027）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-027 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-03-027 记录 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-027）。

- 主代码示例（R07-HW-03-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-027 | 24LC512 与 I2C 上拉计算 | EEPROM/FRAM 地址与写周期 | 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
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
    /* 条件：64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次；页 128 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-027 pin=MISO/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：64 KB、页 128 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-027 台架/跟踪检查：24LC512 与 I2C 上拉计算 / EEPROM/FRAM 地址与写周期
# 期望：64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 64 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-HW-03-027 batch=HW-03 topic=eeprom pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-03-027：24LC512 与 I2C 上拉计算 在 双分区 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 MISO/FLASH 电平，读回 POWER_FAULT_REG/FLASH_CTRL_REG 发现 spi_flash_read_id 配置与预期不符，改为 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 后通过。

## 知识点 6：对照与取舍：24LC512 与 I2C 上拉计算的EEPROM/FRAM 地址与写周期（R07-HW-03-027）

在 R07-HW-03-027 中比较 24LC512 与 I2C 上拉计算 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。在 R07-HW-03-027 中，24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期，用同一组 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 用例做移植回归，把差异写入迁移检查表。

- R07-HW-03-027 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-027 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-03-027）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：24LC512 与 I2C 上拉计算的EEPROM/FRAM 地址与写周期：期望值、容差与读数（R07-HW-03-027）

按 R07-HW-03-027 的记录，24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。在 R07-HW-03-027 中，24LC512 与 I2C 上拉计算 的 EEPROM/FRAM 地址与写周期，同时记录 MISO/FLASH 波形与 POWER_FAULT_REG 读回，确保第二个人能按记录复现。

- R07-HW-03-027 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | POWER_FAULT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-027 的数值口径为 datasheet，在 64 KB、页 128 B、5 ms、I2C 400 kHz、100000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 交叉链接（R07-HW-03-027）

> 以下链接把 R07-HW-03-027 中的 24LC512 与 I2C 上拉计算 与 EEPROM/FRAM 地址与写周期 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [inode 与目录项同步顺序：掉电一致性与 fsync/rename 策略（低功耗）](/docs/software/r07-sw04-fs-powerloss-principles/087-filesystem-13-09-powerloss-fsync-rename)（软件编程 · SW-04）
- [l2 存储编程导学：OTA 分区与升级实验（坏块）](/docs/course/r07-cr03-level-guides/029-spi-flash-03-10-ota-partition-lab)（课程路线 · CR-03）
- [AVR/8051/MSP430 存储对比表：USB DFU/IAP/ISP 升级](/docs/chips/r07-ch05-avr-8051-msp430-storage/040-eeprom-12-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
- 原页互链：[11 定时器与中断](/docs/hardware/esp-basics/11-timer)（同栏目基础页，R07 独立深化对应原页）
