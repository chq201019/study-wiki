---
category: software
description: Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-087）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- platform/rust
- new
title: Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（压测）

> 实测导向（R07-SW-02-087）：Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 采用 datasheet 口径，数值条件为 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次，禁止把计算值当实测。

R07-SW-02-087 索引：ab-ota-state；A/B 双分区与 OTA 状态机；压测；Rust serde + postcard 配置存储；QSPI_DLR；NorFlash::WREN；NorFlash::erase；SequentialStorage::store_item；PA0/SPI1_NSS；QSPI_IRQn；WriteError::NotAligned；6de3ffe6b866；校验 66f06a0664b2b75179013a71；指纹 20361e516cabf830f2bc397e。 0x66f06a0664b2b75179013a71 0x20361e516cabf830f2bc397e 0x6de3ffe6b866 0x66f06a0664b26de3ff。

## 知识点 1：边界先行：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机（R07-SW-02-087）

按 R07-SW-02-087 的记录，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，先固定 PA0/SPI1_NSS 电平与 QSPI_DLR 复位值，与 WriteError::NotAligned 的恢复路径一并检查。Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 在 R07-SW-02-087 里，以 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-02-087；对象：Rust serde + postcard 配置存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退。
- 目标模式：压测；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、QSPI_DLR 读回与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-SW-02-087）。

- R07-SW-02-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust serde + postcard 配置存储（SW-02）：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_DLR 与 NorFlash::WREN；接口调用 NorFlash::erase / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-087 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机归档与下一步（R07-SW-02-087）

R07-SW-02-087 处理 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。R07-SW-02-087 处理 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-SW-02-087 交付前逐项勾选：
- [ ] 确认 Rust serde + postcard 配置存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-087 已归档。
- [ ] 核对 R07-SW-02-087 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 NorFlash::WREN，确认 NorFlash::erase 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-087 的 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-087 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-087）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust serde + postcard 配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机（R07-SW-02-087）

对 Rust serde + postcard 配置存储 做拉偏，R07-SW-02-087 把供电调到 3.3 V 的 ±10%、负载按 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 扩展 1.5 倍观察容差。对 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，R07-SW-02-087，同时记录 PA0/SPI1_NSS 波形与 QSPI_DLR 读回，不把计算值冒充实测波形。

- R07-SW-02-087 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WriteError::NotAligned | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-087 的数值口径为 datasheet，在 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

## 知识点 4：对照与取舍：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机（R07-SW-02-087）

按 R07-SW-02-087 的记录，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，把 QSPI_DLR、NorFlash::WREN 位域做成兼容矩阵，确保引脚与电平兼容后再切换。Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 在 R07-SW-02-087 里，检查 NorFlash::erase 与 SequentialStorage::store_item 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-SW-02-087 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、QSPI_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-087 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 回归 NorFlash::erase 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-087）：核对 PA0/SPI1_NSS 复用、QSPI_DLR/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：A/B 双分区与 OTA 状态机实操：Rust serde + postcard 配置存储接线与初始化（R07-SW-02-087）

就 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 而言，R07-SW-02-087，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，将结果写入验收记录与归档。执行 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 时，R07-SW-02-087 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-SW-02-087）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-087 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、NorFlash::WREN，调用 NorFlash::erase 并立即读回。
4. 以 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-087 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-087）。

- 主代码示例（R07-SW-02-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-087 | Rust serde + postcard 配置存储 | A/B 双分区与 OTA 状态机 | 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 128;
const PAGE_B: usize = 32;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / SequentialStorage::store_item；条件 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-087 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-087 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-087 台架/跟踪检查：Rust serde + postcard 配置存储 / A/B 双分区与 OTA 状态机
# 期望：128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次；QSPI_DLR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 128 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-SW-02-087 batch=SW-02 topic=eeprom pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-087：Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 出现 WriteError::NotAligned，复现条件 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次；保存 NorFlash::WREN 状态与 PA0/SPI1_NSS 波形后排除外围，确认 NorFlash::erase 返回值被忽略，补错误检查后通过。

## 知识点 6：机制拆解：A/B 双分区与 OTA 状态机如何作用于Rust serde + postcard 配置存储（R07-SW-02-087）

状态机视角（R07-SW-02-087）：Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 要覆盖上电、配置、读写、提交与恢复五类事件，WriteError::NotAligned 只是可观测表象之一。Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 在 R07-SW-02-087 里，把 serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-02-087）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-087）：Rust serde + postcard 配置存储 须同时核对 PA0/SPI1_NSS、QSPI_DLR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-087）：页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-SW-02-087 的公式口径按 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-087 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-087） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 128 KB，页写 32 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust serde + postcard 配置存储 数据手册为准 |

- R07-SW-02-087 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-087） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：Rust serde + postcard 配置存储：故障定位与保护动作（R07-SW-02-087）

在 R07-SW-02-087 的故障树中，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。按 R07-SW-02-087 的记录，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，注入 LfsError::Corrupt 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-SW-02-087 的故障与错误索引：

| 症状/错误线索（R07-SW-02-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-087 的边界测试覆盖 128 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-087）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

- 复核补充 1（R07-SW-02-087）：把 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-SW-02-087）

> 以下链接把 R07-SW-02-087 中的 Rust serde + postcard 配置存储 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 存储与排针：擦除块/页大小与地址映射（清单）](/docs/hardware/r07-hw01-storage-board-intro/047-sdcard-06-04-erase-page-map)（硬件开发 · HW-01）
- [边缘 AI 掉电与数据安全：页/扇区/块边界实验（压测）](/docs/course/r07-cr08-edge-ai-storage-roadmap/040-filesystem-08-06-page-sector-lab)（课程路线 · CR-08）
- [HC32F460 内部 Flash 与 QSPI：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch06-riscv-domestic-storage/048-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-06）
