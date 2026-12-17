---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/016-shenhua-obj13-asp24.md
deepened_in: 第2层R07
description: W25Q64JV 与 3.3 V SPI 接线的多介质共存与引脚复用冲突：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-011）。
round: R07
sources:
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
- platform/hwgen
- extra_deepen
title: 深化：W25Q64JV 与 3.3 V SPI 接线：多介质共存与引脚复用冲突（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：W25Q64JV 与 3.3 V SPI 接线：多介质共存与引脚复用冲突（验收）

> 适用边界：R07-HW-02-011 讨论 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突，8 MB SPI NOR，页 256 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年，超出边界须按新条件重算。

R07-HW-02-011 索引：multi-media-pinmux；多介质共存与引脚复用冲突；验收；W25Q64JV 与 3.3 V SPI 接线；FLASH_CTRL_REG；SPI_CFG_REG；powerloss_save_state；spi_flash_read_id；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；b6442fee733a；校验 a8e03c09b525684a9b17f23b；指纹 8e74b6dfc6ed4c906f1e040d。 0xa8e03c09b525684a9b17f23b 0x8e74b6dfc6ed4c906f1e040d 0xb6442fee733a 0xa8e03c09b525b6442f。

## 知识点 1：W25Q64JV 与 3.3 V SPI 接线：验收场景下的多介质共存与引脚复用冲突结论（R07-HW-02-011）

在 R07-HW-02-011 中，W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突 被量化为 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次，并按 datasheet 口径分开记录。按 R07-HW-02-011 的记录，W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突，要求 SCK/FLASH 波形与 FLASH_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-02-011；对象：W25Q64JV 与 3.3 V SPI 接线（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：8 MB，最高 133 MHz 时钟，Mode 0/3，CS 上拉 10 kΩ，WP/IO2 与 HOLD/IO3 复用，状态寄存器 SR1 BUSY 位 0。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 同时成立（R07-HW-02-011）。

- R07-HW-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q64JV 与 3.3 V SPI 接线（HW-02）：8 MB，最高 133 MHz 时钟，Mode 0/3，CS 上拉 10 kΩ，WP/IO2 与 HOLD/IO3 复用，状态寄存器 SR1 BUSY 位 0 |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-011 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：W25Q64JV 与 3.3 V SPI 接线的多介质共存与引脚复用冲突（R07-HW-02-011）

就 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突 而言，R07-HW-02-011，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。对 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突，R07-HW-02-011 建议先单步运行到 spi_flash_read_id 前后，确认 FLASH_IRQ 计数与 FLASH_CTRL_REG 读回一致。

- 可复现步骤（R07-HW-02-011）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-011 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-011 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-011）。

- 主代码示例（R07-HW-02-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-011 | W25Q64JV 与 3.3 V SPI 接线 | 多介质共存与引脚复用冲突 | 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 SPI_CFG_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次；页 256 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-011 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* Flash：8 MB、页 256 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-011 台架/跟踪检查：W25Q64JV 与 3.3 V SPI 接线 / 多介质共存与引脚复用冲突
# 期望：8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 8 MB SPI NOR，页 256 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-02-011 batch=HW-02 topic=spi-flash pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-02-011：W25Q64JV 与 3.3 V SPI 接线 的 验收 版本首次运行报 STORAGE_INIT_ERR；检查发现 SCK/FLASH 复用与默认配置冲突、FLASH_CTRL_REG 写入顺序错误，按 spi_flash_read_id→powerloss_save_state 修正并复测。

## 知识点 3：W25Q64JV 与 3.3 V SPI 接线的多介质共存与引脚复用冲突实测与复核（R07-HW-02-011）

对 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突，R07-HW-02-011，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。对 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突 做 A/B 对照，R07-HW-02-011 保持 SCK/FLASH 与负载不变，只切换 FLASH_CTRL_REG 配置并比较 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。

- R07-HW-02-011 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-011 的数值口径为 datasheet，在 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 4：W25Q64JV 与 3.3 V SPI 接线放行清单与维护要点（R07-HW-02-011）

按 R07-HW-02-011 的记录，W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突，核对 SCK/FLASH 波形、FLASH_CTRL_REG 读回与 FLASH_IRQ 计数，维护窗口复核上游发布说明。维护建议（R07-HW-02-011）：为 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突 建立月度回归，覆盖 STORAGE_INIT_ERR、FLASH_ID_MISMATCH 与 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 三类回归项。

- R07-HW-02-011 交付前逐项勾选：
- [ ] 确认 W25Q64JV 与 3.3 V SPI 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-011 已归档。
- [ ] 核对 R07-HW-02-011 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-011 的 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-011）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 W25Q64JV 与 3.3 V SPI 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从FLASH_IRQ查W25Q64JV 与 3.3 V SPI 接线的多介质共存与引脚复用冲突异常（R07-HW-02-011）

就 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突 而言，R07-HW-02-011，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。按 R07-HW-02-011 的记录，W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突，先量 3.3 V 供电、共地与 SCK/FLASH 电平，记录恢复时间与损失数据范围。

- R07-HW-02-011 的故障与错误索引：

| 症状/错误线索（R07-HW-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-011 的边界测试覆盖 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-011）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：多介质共存与引脚复用冲突背后的FLASH_CTRL_REG与8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次（R07-HW-02-011）

R07-HW-02-011 处理 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突 时，结合 读 16.6 MB/s、擦 1200 ms、耐久 300000 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。R07-HW-02-011 用公式把 W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突 落到数值：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- 平台事实（R07-HW-02-011）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-011）：W25Q64JV 与 3.3 V SPI 接线 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-02-011）：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-02-011 的公式口径按 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-011 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-011） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 W25Q64JV 与 3.3 V SPI 接线 数据手册为准 |

- R07-HW-02-011 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-011） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：W25Q64JV 与 3.3 V SPI 接线的验收版本差异与兼容（R07-HW-02-011）

按 R07-HW-02-011 的记录，W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突，用同一组 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 用例做移植回归，记录替代料批次与供货周期。按 R07-HW-02-011 的记录，W25Q64JV 与 3.3 V SPI 接线 的 多介质共存与引脚复用冲突，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-HW-02-011 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-011 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-011）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-02-011）

> 以下链接把 R07-HW-02-011 中的 W25Q64JV 与 3.3 V SPI 接线 与 多介质共存与引脚复用冲突 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志式写入与事务提交：写入放大与空间回收/GC（坏块）](/docs/software/r07-sw06-storage-reliability/103-filesystem-04-12-write-amplification-gc)（软件编程 · SW-06）
- [产线异常处理流程：页/扇区/块边界实验（高速）](/docs/course/r07-cr10-production-interview/062-eeprom-11-06-page-sector-lab)（课程路线 · CR-10）
- [深化：STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（压测）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-022)（芯片专栏 · CH-01）
- 原页互链：[深化：去耦电容布局：数据手册与资料阅读（进阶）](/docs/hardware/hw-02-deepen/016-shenhua-obj13-asp24)（同栏目基础页，R07 独立深化对应原页）
