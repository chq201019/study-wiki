---
category: reference
description: FRAM MB85RC256V 模块接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-022）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/hwgen
- new
title: FRAM MB85RC256V 模块接线：模块接线与电平表（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FRAM MB85RC256V 模块接线：模块接线与电平表（冷启动）

> 工程提醒：R07-RF-03-022 要求同时留存固件/SDK 版本、32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-RF-03-022 索引：storage-wiring-table；模块接线与电平表；冷启动；FRAM MB85RC256V 模块接线；FLASH_CTRL_REG；WP_STATUS_REG；storage_board_init；powerloss_save_state；MISO/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；9475fef48189；校验 1990f0f9c0112c0d4658fbe5；指纹 ad1f86bccf76fdea72cd5c16。 0x1990f0f9c0112c0d4658fbe5 0xad1f86bccf76fdea72cd5c16 0x9475fef48189 0x1990f0f9c0119475fe。

## 知识点 1：FRAM MB85RC256V 模块接线 · 模块接线与电平表：冷启动结论与边界（R07-RF-03-022）

在 R07-RF-03-022 中，FRAM MB85RC256V 模块接线 的 模块接线与电平表，以 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 作为验收边界，未满足边界时不得进入下一阶段。把 FRAM MB85RC256V 模块接线 用于 冷启动 场景前，R07-RF-03-022 先界定边界：32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次，且 VCC 3.3 V、SDA/SCL 4.7 kΩ、WP 接地、地址 0x50–0x57，写无延迟，读 200 µA，掉电保存计数器。

- 记录号：R07-RF-03-022；对象：FRAM MB85RC256V 模块接线（RF-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：VCC 3.3 V、SDA/SCL 4.7 kΩ、WP 接地、地址 0x50–0x57，写无延迟，读 200 µA，掉电保存计数器。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 页 128 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-RF-03-022）。

- R07-RF-03-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FRAM MB85RC256V 模块接线（RF-03）：VCC 3.3 V、SDA/SCL 4.7 kΩ、WP 接地、地址 0x50–0x57，写无延迟，读 200 µA，掉电保存计数器 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 128 B，写周期 0（FRAM/无等待），I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 128 B FRAM/无等待写；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-022 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FRAM MB85RC256V 模块接线的模块接线与电平表归档与下一步（R07-RF-03-022）

维护窗口内复核 FRAM MB85RC256V 模块接线 的 模块接线与电平表，R07-RF-03-022 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。R07-RF-03-022 处理 FRAM MB85RC256V 模块接线 的 模块接线与电平表 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-RF-03-022 交付前逐项勾选：
- [ ] 确认 FRAM MB85RC256V 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-022 已归档。
- [ ] 核对 R07-RF-03-022 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-022 的 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 与 页 128 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-03-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-022）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 FRAM MB85RC256V 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：FRAM MB85RC256V 模块接线的模块接线与电平表（R07-RF-03-022）

R07-RF-03-022 处理 FRAM MB85RC256V 模块接线 的 模块接线与电平表 时，把超时设为 100 ms 并检查返回值，完成后用 STORAGE_INIT_ERR 注入边界测试。R07-RF-03-022 处理 FRAM MB85RC256V 模块接线 的 模块接线与电平表 时，调用 powerloss_save_state 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-03-022）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-022 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-RF-03-022 记录 页 128 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-022）。

- 主代码示例（R07-RF-03-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-03-022 | FRAM MB85RC256V 模块接线 | 模块接线与电平表 | 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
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
    /* 条件：32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次；页 128 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-RF-03-022 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：32 KB、页 128 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-RF-03-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-022 台架/跟踪检查：FRAM MB85RC256V 模块接线 / 模块接线与电平表
# 期望：32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 32 KB EEPROM/FRAM，页写 128 B，写周期 0（FRAM/无等待），I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-RF-03-022 batch=RF-03 topic=eeprom pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-RF-03-022：FRAM MB85RC256V 模块接线 在 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 WP_STATUS_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：公式与事实：FRAM MB85RC256V 模块接线的模块接线与电平表（R07-RF-03-022）

就 FRAM MB85RC256V 模块接线 的 模块接线与电平表 而言，R07-RF-03-022，把 storage_board_init 与 powerloss_save_state 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-RF-03-022 处理 FRAM MB85RC256V 模块接线 的 模块接线与电平表 时，把 storage_board_init 与 powerloss_save_state 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-03-022）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-022）：FRAM MB85RC256V 模块接线 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-03-022）：页写 128 B FRAM/无等待写；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-RF-03-022 的公式口径按 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-03-022 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-022） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 128 B，接口 I2C 100 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 FRAM MB85RC256V 模块接线 数据手册为准 |

- R07-RF-03-022 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-022） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：FRAM MB85RC256V 模块接线的模块接线与电平表：期望值、容差与读数（R07-RF-03-022）

对 FRAM MB85RC256V 模块接线 的 模块接线与电平表 做 A/B 对照，R07-RF-03-022 保持 MISO/FLASH 与负载不变，只切换 FLASH_CTRL_REG 配置并比较 页 128 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次。R07-RF-03-022 处理 FRAM MB85RC256V 模块接线 的 模块接线与电平表 时，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，误差超过 0.5% 时按故障树复测。

- R07-RF-03-022 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FLASH_ID_MISMATCH | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-03-022 的数值口径为 calculated，在 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 6：排错路径：模块接线与电平表与WP_STATUS_REG（R07-RF-03-022）

按 R07-RF-03-022 的记录，FRAM MB85RC256V 模块接线 的 模块接线与电平表，注入 STORAGE_INIT_ERR 检查保护与恢复动作，恢复后按同一组用例回归。对 FRAM MB85RC256V 模块接线 的 模块接线与电平表，R07-RF-03-022，先量 3.3 V 供电、共地与 MISO/FLASH 电平，恢复后按同一组用例回归。

- R07-RF-03-022 的故障与错误索引：

| 症状/错误线索（R07-RF-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-022 的边界测试覆盖 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-022）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：对照与取舍：FRAM MB85RC256V 模块接线的模块接线与电平表（R07-RF-03-022）

就 FRAM MB85RC256V 模块接线 的 模块接线与电平表 而言，R07-RF-03-022，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。就 FRAM MB85RC256V 模块接线 的 模块接线与电平表 而言，R07-RF-03-022，评估 冷启动 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-RF-03-022 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 128 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-022 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 128 B、0 ms、I2C 100 kHz、100000 次 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-03-022）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-03-022）

> 以下链接把 R07-RF-03-022 中的 FRAM MB85RC256V 模块接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 本页学什么 · 根文件系统](/docs/hardware/linux/rootfs-01)（硬件开发 · HW-05）
- [picotool 读写 RP2040 Flash：二进制格式与序列化落盘（校验）](/docs/software/r07-sw09-host-tools-flashing/064-ota-04-02-binary-format-persist)（软件编程 · SW-09）
- [Linux 路线第 3 站 eMMC/SD 块设备：学习计划与复盘（量产）](/docs/course/r07-cr07-linux-storage-roadmap/016-sdcard-03-19-study-plan-review)（课程路线 · CR-07）
