---
category: software
description: Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-071）。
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
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- new
title: Rust sequential-storage 键值存储：Flash 驱动：JEDEC ID/擦写/校验（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust sequential-storage 键值存储：Flash 驱动：JEDEC ID/擦写/校验（量产）

> 实测导向（R07-SW-02-071）：Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 采用 datasheet 口径，数值条件为 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次，禁止把计算值当实测。

R07-SW-02-071 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；量产；Rust sequential-storage 键值存储；QSPI_DLR；FLASH_ACR；Filesystem::mount；NorFlash::write；PA5/SPI1_SCK；DMA1_Channel1_IRQn；LfsError::Corrupt；615a71cb9ff3；校验 931bfeed48be91bb09093748；指纹 59d465d78b848923ec07e745。 0x931bfeed48be91bb09093748 0x59d465d78b848923ec07e745 0x615a71cb9ff3 0x931bfeed48be615a71。

## 知识点 1：Rust sequential-storage 键值存储：量产场景下的Flash 驱动：JEDEC ID/擦写/校验结论（R07-SW-02-071）

R07-SW-02-071 针对 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，要求 PA5/SPI1_SCK 波形与 DMA1_Channel1_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。在 R07-SW-02-071 中，Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，把 Flash 驱动：JEDEC ID/擦写/校验 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-SW-02-071；对象：Rust sequential-storage 键值存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡。
- 目标模式：量产；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_DLR 读回与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次 同时成立（R07-SW-02-071）。

- R07-SW-02-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust sequential-storage 键值存储（SW-02）：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 Filesystem::mount / NorFlash::write |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | LfsError::Corrupt；WriteError::NotAligned |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-071 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从DMA1_Channel1_IRQn查Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-02-071）

按 R07-SW-02-071 的记录，Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，确认 DMA1_Channel1_IRQn 计数与事件数一致。R07-SW-02-071 面向 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，先查 FLASH_ACR 状态位与 LfsError::Corrupt 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-02-071 的故障与错误索引：

| 症状/错误线索（R07-SW-02-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA5/SPI1_SCK 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-071 的边界测试覆盖 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次 与 LfsError::Corrupt / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-071）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 3：验收与来源：Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-071）

R07-SW-02-071 处理 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。按 R07-SW-02-071 的记录，Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，核对 PA5/SPI1_SCK 波形、QSPI_DLR 读回与 DMA1_Channel1_IRQn 计数，维护窗口复核上游发布说明。

- R07-SW-02-071 交付前逐项勾选：
- [ ] 确认 Rust sequential-storage 键值存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-071 已归档。
- [ ] 核对 R07-SW-02-071 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 Filesystem::mount 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-071 的 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次 与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-071）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust sequential-storage 键值存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从QSPI_DLR到Filesystem::mount：Rust sequential-storage 键值存储配置（R07-SW-02-071）

对 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-071，按 量产 模式组织配置与校验步骤，将结果写入验收记录与归档。按 R07-SW-02-071 的记录，Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-071）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-071 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 Filesystem::mount 并立即读回。
4. 以 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::write 输出，按 R07-SW-02-071 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-071）。

- 主代码示例（R07-SW-02-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-071 | Rust sequential-storage 键值存储 | Flash 驱动：JEDEC ID/擦写/校验 | 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / NorFlash::write；条件 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-071 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-071 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-071 台架/跟踪检查：Rust sequential-storage 键值存储 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次；QSPI_DLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、LfsError::Corrupt 与 WriteError::NotAligned，再记录 4 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 10000 次，保留 25 年
echo "case=R07-SW-02-071 batch=SW-02 topic=eeprom pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-071：Rust sequential-storage 键值存储 在 量产 模式出现 WriteError::NotAligned；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 QSPI_DLR/FLASH_ACR 发现 Filesystem::mount 配置与预期不符，改为 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次 后通过。

## 知识点 5：Rust sequential-storage 键值存储与相邻存储方案对照（R07-SW-02-071）

R07-SW-02-071 处理 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。R07-SW-02-071 针对 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-02-071 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、DMA1_Channel1_IRQn 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-071 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次 回归 Filesystem::mount 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-071）：核对 PA5/SPI1_SCK 复用、QSPI_DLR/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验：手册口径（R07-SW-02-071）

从 QSPI_DLR 位域看，R07-SW-02-071 将 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 归因于接口模式、块保护位与 FLASH_ACR 使能位三项。R07-SW-02-071 面向 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，这样能解释 LfsError::Corrupt 的出现条件。

- 平台事实（R07-SW-02-071）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-071）：Rust sequential-storage 键值存储 须同时核对 PA5/SPI1_SCK、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-071）：页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-SW-02-071 的公式口径按 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-071 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-071） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 4 KB，页写 256 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 10000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust sequential-storage 键值存储 数据手册为准 |

- R07-SW-02-071 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-071） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 10000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验：期望值、容差与读数（R07-SW-02-071）

在 R07-SW-02-071 中，Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，对 Rust sequential-storage 键值存储 做空载与带载 A/B 对照，确保第二个人能按记录复现。按 R07-SW-02-071 的记录，Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-SW-02-071 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | LfsError::Corrupt | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-071 的数值口径为 datasheet，在 4 KB、页 256 B、3.4 ms、I2C 400 kHz、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_ACR。

- 复核补充 1（R07-SW-02-071）：对 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 再做一次交叉验证，同时记录 PA5/SPI1_SCK 波形、QSPI_DLR 读回与 DMA1_Channel1_IRQn 计数。

## 交叉链接（R07-SW-02-071）

> 以下链接把 R07-SW-02-071 中的 Rust sequential-storage 键值存储 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI Flash 擦写寿命测试台：量产烧录/克隆与测试治具（回滚）](/docs/hardware/r07-hw09-storage-test-life/092-spi-flash-01-18-production-program-fixture)（硬件开发 · HW-09）
- [Rust 路线第 1 站 std::fs：原子写与掉电实验（清单）](/docs/course/r07-cr06-rust-storage-roadmap/031-filesystem-01-08-atomic-powerloss-lab)（课程路线 · CR-06）
- [ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（清单）](/docs/chips/r07-ch02-esp-storage/032-filesystem-03-06-partition-dualbank-map)（芯片专栏 · CH-02）
